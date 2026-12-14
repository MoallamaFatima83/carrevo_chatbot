-- Carrevo database schema
-- Run: psql -U postgres -d carrevo -f database.sql

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    token_version INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW()
);

ALTER TABLE users ADD COLUMN IF NOT EXISTS token_version INTEGER NOT NULL DEFAULT 0;

CREATE TABLE IF NOT EXISTS conversations (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE NOT NULL,
    session_id VARCHAR(64) NOT NULL,
    started_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS messages (
    id SERIAL PRIMARY KEY,
    conversation_id INTEGER REFERENCES conversations(id) ON DELETE CASCADE,
    sender VARCHAR(10) CHECK (sender IN ('user', 'bot')) NOT NULL,
    message_text TEXT NOT NULL,
    detected_intent VARCHAR(80),
    sources JSONB,                 -- [{"title":..., "link":..., "snippet":...}, ...] for research answers
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS skills (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    category VARCHAR(80)
);

CREATE TABLE IF NOT EXISTS career_paths (
    id SERIAL PRIMARY KEY,
    title VARCHAR(120) NOT NULL,
    description TEXT,
    required_skills TEXT[] NOT NULL,   -- e.g. ARRAY['python','sql','statistics']
    avg_salary_range VARCHAR(60)
);

CREATE TABLE IF NOT EXISTS user_skills (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    skill_id INTEGER REFERENCES skills(id) ON DELETE CASCADE,
    proficiency INTEGER CHECK (proficiency BETWEEN 1 AND 5) DEFAULT 1,
    UNIQUE(user_id, skill_id)
);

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

CREATE INDEX IF NOT EXISTS idx_conversations_user ON conversations(user_id);
CREATE INDEX IF NOT EXISTS idx_messages_conversation ON messages(conversation_id);
CREATE UNIQUE INDEX IF NOT EXISTS idx_users_username_ci ON users (LOWER(username));
CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email_ci ON users (LOWER(email));
CREATE UNIQUE INDEX IF NOT EXISTS idx_conversations_user_session ON conversations (user_id, session_id);
CREATE UNIQUE INDEX IF NOT EXISTS idx_career_paths_title_ci ON career_paths (LOWER(title));
CREATE INDEX IF NOT EXISTS idx_roadmap_user_career ON user_roadmap_progress(user_id, career);

-- Seed career paths across many fields so the recommender has broad coverage
INSERT INTO career_paths (title, description, required_skills, avg_salary_range) VALUES
-- Technology / Engineering
('Data Analyst', 'Analyzes data to find trends and support decisions.', ARRAY['python','sql','excel','statistics','data visualization'], '₹4–8 LPA (est.)'),
('Machine Learning Engineer', 'Builds and deploys ML models into production systems.', ARRAY['python','scikit-learn','tensorflow','sql','statistics','mlops'], '₹8–18 LPA (est.)'),
('Frontend Developer', 'Builds user-facing web interfaces.', ARRAY['html','css','javascript','react','ui design'], '₹4–9 LPA (est.)'),
('Backend Developer', 'Builds server-side logic, APIs, and databases.', ARRAY['python','flask','sql','api design','docker'], '₹5–12 LPA (est.)'),
('Data Scientist', 'Extracts insights from data using statistics and ML.', ARRAY['python','pandas','numpy','statistics','machine learning','sql'], '₹7–15 LPA (est.)'),
('DevOps Engineer', 'Automates deployment, CI/CD, and infrastructure.', ARRAY['linux','docker','kubernetes','ci/cd','cloud','scripting'], '₹6–14 LPA (est.)'),
('Mechanical Engineer', 'Designs and analyzes mechanical systems and products.', ARRAY['mechanical design','cad','physics','problem solving'], '₹3–8 LPA (est.)'),
('Cybersecurity Analyst', 'Protects systems and networks from digital threats.', ARRAY['networking','cybersecurity','linux','scripting'], '₹5–12 LPA (est.)'),
('Robotics Engineer', 'Designs and builds robotic and embedded systems.', ARRAY['robotics','embedded systems','circuit design','python'], '₹5–12 LPA (est.)'),
-- Design / Arts
('UI/UX Designer', 'Designs usable, appealing digital product experiences.', ARRAY['figma','ui design','ux research','prototyping','wireframing'], '₹4–9 LPA (est.)'),
('Graphic Designer', 'Creates visual content for branding, print, and digital media.', ARRAY['graphic design','illustration','figma','creative writing'], '₹3–6 LPA (est.)'),
('Fashion Designer', 'Designs clothing and accessories from concept to production.', ARRAY['fashion design','illustration','creative writing'], '₹3–7 LPA (est.)'),
('Interior Designer', 'Plans functional and aesthetic interior spaces.', ARRAY['interior design','cad','creative writing'], '₹3–7 LPA (est.)'),
('Film & Video Editor', 'Edits footage into a polished final video product.', ARRAY['video editing','videography','animation'], '₹3–7 LPA (est.)'),
('Musician / Performer', 'Composes or performs music professionally.', ARRAY['music theory','instrument performance','singing'], '₹2–8 LPA (est.)'),
('Actor', 'Performs roles in film, television, or theatre.', ARRAY['acting','public speaking','dance'], '₹2–10 LPA (est.)'),
-- Commerce / Business
('Chartered Accountant', 'Manages accounts, audits, and tax compliance for clients or firms.', ARRAY['accounting','auditing','taxation','finance'], '₹6–15 LPA (est.)'),
('Financial Analyst', 'Analyzes financial data to guide investment and business decisions.', ARRAY['financial analysis','excel','economics','statistics'], '₹5–12 LPA (est.)'),
('Investment Banker', 'Advises on mergers, acquisitions, and capital raising.', ARRAY['investment banking','financial analysis','stock market analysis'], '₹10–25 LPA (est.)'),
('Marketing Manager', 'Plans and runs marketing campaigns and brand strategy.', ARRAY['marketing','digital marketing','analytics','communication'], '₹5–12 LPA (est.)'),
('Entrepreneur / Business Owner', 'Founds and runs an independent business.', ARRAY['entrepreneurship','sales','leadership','problem solving'], 'Varies widely'),
('HR Manager', 'Manages hiring, culture, and employee relations.', ARRAY['human resources','communication','leadership'], '₹4–9 LPA (est.)'),
('Supply Chain Manager', 'Oversees logistics, procurement, and distribution.', ARRAY['supply chain management','operations management','analytics'], '₹5–11 LPA (est.)'),
-- Science
('Biotechnologist', 'Applies biology and technology to develop products and research.', ARRAY['biotechnology','biology','lab research','genetics'], '₹3–8 LPA (est.)'),
('Environmental Scientist', 'Studies and helps solve environmental problems.', ARRAY['environmental science','biology','chemistry','research methodology'], '₹3–7 LPA (est.)'),
('Research Scientist', 'Conducts scientific research in an academic or industry lab.', ARRAY['lab research','research methodology','statistics'], '₹4–10 LPA (est.)'),
('Astronomer / Astrophysicist', 'Studies celestial objects and the physical universe.', ARRAY['physics','astronomy','statistics','research methodology'], '₹5–12 LPA (est.)'),
-- Medicine / Health
('Physician / Doctor', 'Diagnoses and treats patients (requires medical school + licensing).', ARRAY['anatomy','physiology','clinical research','problem solving'], '₹10–30+ LPA (est.)'),
('Nurse', 'Provides direct patient care in clinical settings.', ARRAY['nursing','anatomy','physiology','communication'], '₹3–7 LPA (est.)'),
('Pharmacist', 'Dispenses medications and advises on their safe use.', ARRAY['pharmacy','pharmacology','chemistry'], '₹4–10 LPA (est.)'),
('Physiotherapist', 'Helps patients recover movement and manage pain.', ARRAY['physiotherapy','anatomy','communication'], '₹3–8 LPA (est.)'),
('Psychologist / Counselor', 'Supports mental health through therapy and assessment.', ARRAY['psychology','counseling','communication','research methodology'], '₹3–8 LPA (est.)'),
('Nutritionist / Dietitian', 'Advises on diet and nutrition for health outcomes.', ARRAY['nutrition','biology','communication'], '₹3–7 LPA (est.)'),
-- Law / Humanities / Social Science
('Lawyer', 'Advises and represents clients on legal matters.', ARRAY['law','constitutional law','public speaking','critical thinking'], '₹4–15 LPA (est.)'),
('Journalist', 'Researches and reports news and current events.', ARRAY['journalism','content writing','communication','research methodology'], '₹3–7 LPA (est.)'),
('Content Writer / Editor', 'Writes and edits written content for print or digital media.', ARRAY['content writing','editing','creative writing'], '₹2–6 LPA (est.)'),
('Teacher / Professor', 'Educates students in a subject area at school or university level.', ARRAY['teaching','curriculum design','communication','public speaking'], '₹3–8 LPA (est.)'),
('Political Scientist / Policy Analyst', 'Researches and advises on government policy and political systems.', ARRAY['political science','research methodology','critical thinking'], '₹4–10 LPA (est.)'),
('Social Worker', 'Supports individuals and communities facing hardship.', ARRAY['sociology','counseling','communication'], '₹2–5 LPA (est.)'),
('Translator / Linguist', 'Translates or studies languages professionally.', ARRAY['linguistics','translation','communication'], '₹3–7 LPA (est.)'),
-- Cross-field
('Product Manager', 'Defines product strategy and coordinates delivery.', ARRAY['communication','roadmapping','agile','stakeholder management','analytics'], '₹8–20 LPA (est.)')
ON CONFLICT DO NOTHING;
