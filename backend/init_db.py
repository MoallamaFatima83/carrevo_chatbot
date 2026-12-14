"""
Database initializer for Carrevo.
Safely creates missing tables and indexes without dropping or modifying existing data.
"""

import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from dotenv import load_dotenv
load_dotenv(os.path.join(BASE_DIR, ".env"), override=False)

from db import get_connection

def init_database():
    print("[Carrevo] Connecting to PostgreSQL...")
    try:
        conn = get_connection()
    except Exception as e:
        print(f"[Error] Could not connect to PostgreSQL: {e}")
        print("Please verify your PostgreSQL service is running and credentials in backend/.env are correct.")
        return False

    try:
        with conn.cursor() as cur:
            # 1. users table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id SERIAL PRIMARY KEY,
                    username VARCHAR(80) UNIQUE NOT NULL,
                    email VARCHAR(120) UNIQUE NOT NULL,
                    password_hash VARCHAR(255) NOT NULL,
                    token_version INTEGER NOT NULL DEFAULT 0,
                    created_at TIMESTAMP DEFAULT NOW()
                );
                ALTER TABLE users ADD COLUMN IF NOT EXISTS token_version INTEGER NOT NULL DEFAULT 0;
            """)

            # 2. conversations table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS conversations (
                    id SERIAL PRIMARY KEY,
                    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE NOT NULL,
                    session_id VARCHAR(64) NOT NULL,
                    started_at TIMESTAMP DEFAULT NOW()
                );
            """)

            # 3. messages table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS messages (
                    id SERIAL PRIMARY KEY,
                    conversation_id INTEGER REFERENCES conversations(id) ON DELETE CASCADE,
                    sender VARCHAR(10) CHECK (sender IN ('user', 'bot')) NOT NULL,
                    message_text TEXT NOT NULL,
                    detected_intent VARCHAR(80),
                    sources JSONB,
                    created_at TIMESTAMP DEFAULT NOW()
                );
            """)

            # 4. skills table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS skills (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) UNIQUE NOT NULL,
                    category VARCHAR(80)
                );
            """)

            # 5. career_paths table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS career_paths (
                    id SERIAL PRIMARY KEY,
                    title VARCHAR(120) NOT NULL,
                    description TEXT,
                    required_skills TEXT[] NOT NULL,
                    avg_salary_range VARCHAR(60)
                );
            """)

            # 6. user_skills table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS user_skills (
                    id SERIAL PRIMARY KEY,
                    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                    skill_id INTEGER REFERENCES skills(id) ON DELETE CASCADE,
                    proficiency INTEGER CHECK (proficiency BETWEEN 1 AND 5) DEFAULT 1,
                    UNIQUE(user_id, skill_id)
                );
            """)

            # 7. quiz tables
            cur.execute("""
                CREATE TABLE IF NOT EXISTS quiz_questions (
                    id SERIAL PRIMARY KEY,
                    question_text TEXT NOT NULL,
                    skill_tag VARCHAR(80) NOT NULL,
                    option_a TEXT, option_b TEXT, option_c TEXT, option_d TEXT,
                    correct_option CHAR(1) CHECK (correct_option IN ('a','b','c','d'))
                );

                CREATE TABLE IF NOT EXISTS quiz_attempts (
                    id SERIAL PRIMARY KEY,
                    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                    score INTEGER NOT NULL,
                    total_questions INTEGER NOT NULL,
                    taken_at TIMESTAMP DEFAULT NOW()
                );
            """)

            # 8. user_roadmap_progress table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS user_roadmap_progress (
                    id SERIAL PRIMARY KEY,
                    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE NOT NULL,
                    career VARCHAR(120) NOT NULL,
                    step_index INTEGER NOT NULL,
                    skill VARCHAR(100) NOT NULL,
                    status VARCHAR(40) NOT NULL DEFAULT 'Not Started',
                    notes TEXT,
                    updated_at TIMESTAMP DEFAULT NOW(),
                    UNIQUE(user_id, career, skill)
                );
            """)

            # 9. Performance & uniqueness indexes
            cur.execute("""
                CREATE INDEX IF NOT EXISTS idx_conversations_user ON conversations(user_id);
                CREATE INDEX IF NOT EXISTS idx_messages_conversation ON messages(conversation_id);
                CREATE UNIQUE INDEX IF NOT EXISTS idx_users_username_ci ON users (LOWER(username));
                CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email_ci ON users (LOWER(email));
                CREATE UNIQUE INDEX IF NOT EXISTS idx_conversations_user_session ON conversations (user_id, session_id);
                CREATE UNIQUE INDEX IF NOT EXISTS idx_career_paths_title_ci ON career_paths (LOWER(title));
                CREATE INDEX IF NOT EXISTS idx_roadmap_user_career ON user_roadmap_progress(user_id, career);
            """)

            # 10. Seed default career paths if table is empty
            cur.execute("SELECT COUNT(*) FROM career_paths;")
            count = cur.fetchone()[0]
            if count == 0:
                print("[Carrevo] Seeding initial career paths...")
                cur.execute("""
                    INSERT INTO career_paths (title, description, required_skills, avg_salary_range) VALUES
                    ('Data Analyst', 'Analyzes data to find trends and support decisions.', ARRAY['python','sql','excel','statistics','data visualization'], '$55k - $85k'),
                    ('Machine Learning Engineer', 'Builds and deploys ML models into production systems.', ARRAY['python','scikit-learn','tensorflow','sql','statistics','mlops'], '$95k - $150k'),
                    ('Frontend Developer', 'Builds user-facing web interfaces.', ARRAY['html','css','javascript','react','ui design'], '$60k - $100k'),
                    ('Backend Developer', 'Builds server-side logic, APIs, and databases.', ARRAY['python','flask','sql','api design','docker'], '$65k - $110k'),
                    ('Data Scientist', 'Extracts insights from data using statistics and ML.', ARRAY['python','pandas','numpy','statistics','machine learning','sql'], '$85k - $135k'),
                    ('DevOps Engineer', 'Automates deployment, CI/CD, and infrastructure.', ARRAY['linux','docker','kubernetes','ci/cd','cloud','scripting'], '$80k - $130k'),
                    ('Cybersecurity Analyst', 'Protects systems and networks from digital threats.', ARRAY['networking','cybersecurity','linux','scripting'], '$70k - $120k'),
                    ('UI/UX Designer', 'Designs usable, appealing digital product experiences.', ARRAY['figma','ui design','ux research','prototyping','wireframing'], '$60k - $100k')
                    ON CONFLICT DO NOTHING;
                """)

        conn.commit()
        print("[Carrevo] Database tables and indexes verified successfully.")
        return True
    finally:
        conn.close()

if __name__ == "__main__":
    success = init_database()
    sys.exit(0 if success else 1)
