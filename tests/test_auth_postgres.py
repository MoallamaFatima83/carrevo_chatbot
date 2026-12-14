"""PostgreSQL-backed registration, login, logout, and history tests."""

import os
import secrets
import sys
import unittest
import uuid

BACKEND_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend"))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

os.environ["JWT_SECRET"] = secrets.token_hex(32)

from app import app
from db import get_connection, get_or_create_conversation, log_message
from werkzeug.security import check_password_hash


class AuthPostgresIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        app.config["TESTING"] = True
        cls.app = app

    def setUp(self):
        self.client = self.app.test_client()
        self.created_emails = []

    def tearDown(self):
        if not self.created_emails:
            return
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM users WHERE email = ANY(%s);", (self.created_emails,))
            conn.commit()
        finally:
            conn.close()

    def register_user(self):
        suffix = uuid.uuid4().hex
        username = f"test-{suffix}"
        email = f"test-{suffix}@example.test"
        password = secrets.token_urlsafe(24)
        self.created_emails.append(email)
        response = self.client.post(
            "/api/auth/register",
            json={"username": username, "email": email, "password": password},
        )
        self.assertEqual(response.status_code, 201, response.get_json())
        return response.get_json(), username, email, password

    def test_registration_login_hash_duplicates_and_logout(self):
        registered, username, email, password = self.register_user()
        user = registered["user"]

        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT username, email, password_hash FROM users WHERE id = %s;", (user["id"],))
                stored_username, stored_email, password_hash = cur.fetchone()
        finally:
            conn.close()

        self.assertEqual(stored_username, username)
        self.assertEqual(stored_email, email)
        self.assertNotEqual(password_hash, password)
        self.assertTrue(password_hash.startswith("scrypt:"))
        self.assertTrue(check_password_hash(password_hash, password))

        duplicate_email = self.client.post(
            "/api/auth/register",
            json={"username": f"other-{uuid.uuid4().hex}", "email": email, "password": password},
        )
        self.assertEqual(duplicate_email.status_code, 409)

        duplicate_username = self.client.post(
            "/api/auth/register",
            json={"username": username, "email": f"other-{uuid.uuid4().hex}@example.test", "password": password},
        )
        self.assertEqual(duplicate_username.status_code, 409)

        logged_in = self.client.post("/api/auth/login", json={"email": email, "password": password})
        self.assertEqual(logged_in.status_code, 200)
        token = logged_in.get_json()["token"]

        wrong_password = self.client.post(
            "/api/auth/login", json={"email": email, "password": "incorrect-password"}
        )
        self.assertEqual(wrong_password.status_code, 401)
        self.assertEqual(wrong_password.get_json()["error"], "invalid email or password")

        self.assertEqual(
            self.client.get("/api/chat/history", headers={"Authorization": f"Bearer {token}"}).status_code,
            200,
        )
        logged_out = self.client.post("/api/auth/logout", headers={"Authorization": f"Bearer {token}"})
        self.assertEqual(logged_out.status_code, 200)
        self.assertEqual(
            self.client.get("/api/chat/history", headers={"Authorization": f"Bearer {token}"}).status_code,
            401,
        )

    def test_chat_history_is_scoped_to_authenticated_user(self):
        first, _, _, _ = self.register_user()
        second, _, _, _ = self.register_user()
        shared_session_id = f"test-session-{uuid.uuid4().hex}"

        first_conversation = get_or_create_conversation(shared_session_id, first["user"]["id"])
        second_conversation = get_or_create_conversation(shared_session_id, second["user"]["id"])
        log_message(first_conversation, "user", "first user's private test message")
        log_message(second_conversation, "user", "second user's private test message")

        first_history = self.client.get(
            "/api/chat/history", headers={"Authorization": f"Bearer {first['token']}"}
        )
        second_history = self.client.get(
            "/api/chat/history", headers={"Authorization": f"Bearer {second['token']}"}
        )
        self.assertEqual(first_history.status_code, 200)
        self.assertEqual(second_history.status_code, 200)
        first_messages = [row["message_text"] for row in first_history.get_json()["messages"]]
        second_messages = [row["message_text"] for row in second_history.get_json()["messages"]]
        self.assertIn("first user's private test message", first_messages)
        self.assertNotIn("second user's private test message", first_messages)
        self.assertIn("second user's private test message", second_messages)
        self.assertNotIn("first user's private test message", second_messages)

    def test_delete_conversation_removes_only_selected_owner_conversation(self):
        first, _, _, _ = self.register_user()
        second, _, _, _ = self.register_user()
        target_session_id = f"delete-target-{uuid.uuid4().hex}"
        kept_session_id = f"delete-keep-{uuid.uuid4().hex}"
        second_session_id = f"delete-other-{uuid.uuid4().hex}"

        target_conversation = get_or_create_conversation(target_session_id, first["user"]["id"])
        kept_conversation = get_or_create_conversation(kept_session_id, first["user"]["id"])
        second_conversation = get_or_create_conversation(second_session_id, second["user"]["id"])
        log_message(target_conversation, "user", "message to delete")
        log_message(target_conversation, "bot", "reply to delete")
        log_message(kept_conversation, "user", "message to keep")
        log_message(second_conversation, "user", "other user's message")

        unauthorized = self.client.delete(
            "/api/chat/conversations",
            query_string={"session_id": target_session_id},
            headers={"Authorization": f"Bearer {second['token']}"},
        )
        self.assertEqual(unauthorized.status_code, 404)

        deleted = self.client.delete(
            "/api/chat/conversations",
            query_string={"session_id": target_session_id},
            headers={"Authorization": f"Bearer {first['token']}"},
        )
        self.assertEqual(deleted.status_code, 200)
        self.assertTrue(deleted.get_json()["deleted"])

        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT COUNT(*) FROM messages WHERE conversation_id = %s;", (target_conversation,))
                self.assertEqual(cur.fetchone()[0], 0)
        finally:
            conn.close()

        first_history = self.client.get(
            f"/api/chat/history?session_id={kept_session_id}",
            headers={"Authorization": f"Bearer {first['token']}"},
        )
        second_history = self.client.get(
            f"/api/chat/history?session_id={second_session_id}",
            headers={"Authorization": f"Bearer {second['token']}"},
        )
        self.assertEqual(first_history.status_code, 200)
        self.assertEqual(second_history.status_code, 200)
        self.assertEqual(
            [row["message_text"] for row in first_history.get_json()["messages"]],
            ["message to keep"],
        )
        self.assertEqual(
            [row["message_text"] for row in second_history.get_json()["messages"]],
            ["other user's message"],
        )

        first_conversations = self.client.get(
            "/api/chat/conversations", headers={"Authorization": f"Bearer {first['token']}"}
        ).get_json()["conversations"]
        second_conversations = self.client.get(
            "/api/chat/conversations", headers={"Authorization": f"Bearer {second['token']}"}
        ).get_json()["conversations"]
        self.assertNotIn(target_session_id, [row["session_id"] for row in first_conversations])
        self.assertIn(kept_session_id, [row["session_id"] for row in first_conversations])
        self.assertIn(second_session_id, [row["session_id"] for row in second_conversations])


if __name__ == "__main__":
    unittest.main()