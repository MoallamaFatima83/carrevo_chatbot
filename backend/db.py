"""PostgreSQL connection + query helpers for Carrevo."""

import os
import psycopg2
import psycopg2.extras
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"), override=False)

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "carrevo"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD"),
    "connect_timeout": 5,
}


def get_connection():
    if not DB_CONFIG["password"]:
        raise RuntimeError("DB_PASSWORD must be set in the environment or backend/.env")
    return psycopg2.connect(**DB_CONFIG)


# ---------------------------------------------------------------------------
# Career paths
# ---------------------------------------------------------------------------

def fetch_career_paths():
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute("SELECT title, description, required_skills, avg_salary_range FROM career_paths;")
            return cur.fetchall()
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Users / auth
# ---------------------------------------------------------------------------

def create_user(username, email, password_hash):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO users (username, email, password_hash)
                   VALUES (%s, %s, %s) RETURNING id;""",
                (username, email, password_hash),
            )
            user_id = cur.fetchone()[0]
        conn.commit()
        return user_id
    finally:
        conn.close()


def get_user_by_email(email):
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute("SELECT * FROM users WHERE email = %s;", (email,))
            return cur.fetchone()
    finally:
        conn.close()


def get_user_by_id(user_id):
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(
                "SELECT id, username, email, token_version FROM users WHERE id = %s;",
                (user_id,),
            )
            return cur.fetchone()
    finally:
        conn.close()


def username_or_email_taken(username, email):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT 1 FROM users WHERE LOWER(username) = LOWER(%s) OR LOWER(email) = LOWER(%s);",
                (username, email),
            )
            return cur.fetchone() is not None
    finally:
        conn.close()


def get_user_token_version(user_id):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT token_version FROM users WHERE id = %s;", (user_id,))
            row = cur.fetchone()
            return row[0] if row else None
    finally:
        conn.close()


def increment_user_token_version(user_id):
    """Revoke all issued tokens for a user, including the current session."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE users SET token_version = token_version + 1 WHERE id = %s RETURNING token_version;",
                (user_id,),
            )
            row = cur.fetchone()
        if row:
            conn.commit()
            return row[0]
        return None
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Conversations / messages
# ---------------------------------------------------------------------------

def get_or_create_conversation(session_id, user_id):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT id FROM conversations WHERE session_id = %s AND user_id = %s;",
                (session_id, user_id),
            )
            row = cur.fetchone()
            if row:
                return row[0]
            cur.execute(
                "INSERT INTO conversations (user_id, session_id) VALUES (%s, %s) RETURNING id;",
                (user_id, session_id),
            )
            conv_id = cur.fetchone()[0]
        conn.commit()
        return conv_id
    finally:
        conn.close()


def log_message(conversation_id, sender, message_text, detected_intent=None, sources=None):
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """INSERT INTO messages (conversation_id, sender, message_text, detected_intent, sources)
                   VALUES (%s, %s, %s, %s, %s) RETURNING id;""",
                (conversation_id, sender, message_text, detected_intent,
                 psycopg2.extras.Json(sources) if sources else None),
            )
            msg_id = cur.fetchone()[0]
        conn.commit()
        return msg_id
    finally:
        conn.close()


def fetch_chat_history(user_id, session_id=None, limit=100):
    """Messages for this user, optionally filtered by session_id, oldest first."""
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            if session_id:
                cur.execute(
                    """SELECT m.sender, m.message_text, m.detected_intent, m.sources, m.created_at
                       FROM messages m
                       JOIN conversations c ON c.id = m.conversation_id
                       WHERE c.user_id = %s AND c.session_id = %s
                       ORDER BY m.created_at ASC
                       LIMIT %s;""",
                    (user_id, session_id, limit),
                )
            else:
                cur.execute(
                    """SELECT m.sender, m.message_text, m.detected_intent, m.sources, m.created_at
                       FROM messages m
                       JOIN conversations c ON c.id = m.conversation_id
                       WHERE c.user_id = %s
                       ORDER BY m.created_at ASC
                       LIMIT %s;""",
                    (user_id, limit),
                )
            return cur.fetchall()
    finally:
        conn.close()


def delete_conversation(user_id, session_id):
    """Delete one conversation owned by user_id; its messages cascade via the FK."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """DELETE FROM conversations
                   WHERE user_id = %s AND session_id = %s
                   RETURNING id;""",
                (user_id, session_id),
            )
            deleted = cur.fetchone() is not None
        conn.commit()
        return deleted
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def fetch_recent_conversation_turns(user_id, session_id, limit=10):
    """Fetch the most recent N turns for a specific user+session in chronological order."""
    if not session_id:
        return []
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(
                """SELECT m.sender, m.message_text, m.detected_intent, m.created_at
                   FROM messages m
                   JOIN conversations c ON c.id = m.conversation_id
                   WHERE c.user_id = %s AND c.session_id = %s
                   ORDER BY m.created_at DESC, m.id DESC
                   LIMIT %s;""",
                (user_id, session_id, limit),
            )
            rows = cur.fetchall()
        rows.reverse()
        return [dict(r) for r in rows]
    finally:
        conn.close()


# ---------------------------------------------------------------------------
# Roadmap progress tracking
# ---------------------------------------------------------------------------

def save_roadmap_step_progress(user_id, career, step_index, skill, status, notes=None):
    """Save or update progress for a roadmap step for a specific user."""
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            cur.execute(
                """INSERT INTO user_roadmap_progress (user_id, career, step_index, skill, status, notes, updated_at)
                   VALUES (%s, %s, %s, %s, %s, %s, NOW())
                   ON CONFLICT (user_id, career, skill)
                   DO UPDATE SET status = EXCLUDED.status,
                                 step_index = EXCLUDED.step_index,
                                 notes = COALESCE(EXCLUDED.notes, user_roadmap_progress.notes),
                                 updated_at = NOW()
                   RETURNING id, user_id, career, step_index, skill, status, updated_at;""",
                (user_id, career, step_index, skill, status, notes),
            )
            row = cur.fetchone()
        conn.commit()
        return dict(row) if row else None
    finally:
        conn.close()


def fetch_user_roadmap_progress(user_id, career=None):
    """Fetch roadmap progress records for a user, optionally filtered by career."""
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            if career:
                cur.execute(
                    """SELECT career, step_index, skill, status, notes, updated_at
                       FROM user_roadmap_progress
                       WHERE user_id = %s AND LOWER(career) = LOWER(%s)
                       ORDER BY step_index ASC;""",
                    (user_id, career),
                )
            else:
                cur.execute(
                    """SELECT career, step_index, skill, status, notes, updated_at
                       FROM user_roadmap_progress
                       WHERE user_id = %s
                       ORDER BY career ASC, step_index ASC;""",
                    (user_id,),
                )
            return [dict(r) for r in cur.fetchall()]
    finally:
        conn.close()
