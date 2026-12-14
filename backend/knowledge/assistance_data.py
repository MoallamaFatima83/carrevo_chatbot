"""
Carrevo Career Assistance Knowledge Base.
Resume writing, interview preparation (Technical & HR), internship strategies,
portfolio guidelines, and GitHub/LinkedIn optimization.
"""

ASSISTANCE_DATA = {
    "resume": {
        "title": "Resume Writing & Optimization Guide",
        "beginner_tips": [
            "Choose a length and format that fit your experience, profession, and the employer's instructions.",
            "Use a clear, readable layout and prioritize the information most relevant to the role.",
            "Use reverse-chronological order for work and education when it makes your experience easiest to understand.",
            "Include a portfolio, professional profile, or work sample only when it is relevant and accurate.",
            "Submit the file format requested by the employer and check that all contact details are correct."
        ],
        "project_bullet_formula": (
            "Describe the action you took, the context or responsibility, and the truthful result. Use numbers only when you can verify them.\n"
            "Adapt the example to the profession: a lesson delivered, a customer served, a design created, a process improved, or a study completed."
        ),
        "action_verbs": [
            "Architected", "Engineered", "Developed", "Optimized", "Automated",
            "Implemented", "Designed", "Streamlined", "Accelerated", "Integrated",
            "Reduced", "Orchestrated", "Spearheaded", "Analyzed", "Deployed"
        ],
        "skills_section_guidelines": [
            "Group skills in categories that fit the profession, such as subject knowledge, clinical competencies, accounting, design, languages, or tools.",
            "List skills you can explain and support with education, training, or practical experience.",
            "Avoid rating bars; give concise examples of how you used important skills when relevant."
        ],
        "sample_sections": {
            "header": "Full Name | City, Country | email@domain.com | Relevant professional profile or portfolio",
            "summary": "Candidate with experience or education in [field], strengths in [relevant skills], and a focus on [role or professional goal].",
            "projects_template": (
                "[Relevant work sample, placement, portfolio item, or project]\n"
                "- Purpose: [the need or goal]\n"
                "- Contribution: [what you personally did]\n"
                "- Result: [truthful outcome or learning]"
            )
        }
    },

    "interview": {
        "title": "Comprehensive Interview Preparation Guide",
        "star_method": {
            "name": "The STAR Method for Behavioral & HR Questions",
            "explanation": (
                "S - Situation: Set the scene and give necessary context (1-2 sentences).\n"
                "T - Task: Explain your responsibility or challenge (1 sentence).\n"
                "A - Action: Describe the specific actions YOU took to overcome the challenge (3-4 sentences).\n"
                "R - Result: Share the positive outcome, quantifiable results, and what you learned (1-2 sentences)."
            )
        },
        "hr_questions": [
            {
                "q": "Tell me about yourself.",
                "guide": "Structure as Present -> Past -> Future. 1. What you are currently working on. 2. How your background led you here. 3. Why you are excited about this specific role.",
                "sample_answer": "I am developing my experience in [field or subject]. Through [education, placement, work, or practical experience], I have built strengths in [relevant skills]. I am interested in this role because [specific reason connected to the employer or work], and I hope to contribute by [relevant contribution]."
            },
            {
                "q": "What is your greatest weakness?",
                "guide": "Pick a genuine professional area of improvement that is not critical to the core job, explain what active steps you are taking to improve it.",
                "sample_answer": "Earlier in my projects, I tended to spend too much time perfecting edge cases before shipping an MVP. To address this, I started setting strict milestone deadlines and using agile time-boxing, which has significantly improved my delivery speed."
            },
            {
                "q": "Tell me about a time you faced a difficult challenge.",
                "guide": "Use the STAR method. Choose an example relevant to the role and explain your own actions and what you learned.",
                "sample_answer": "In [situation], I was responsible for [task]. I [actions you actually took], which led to [truthful result]. I learned [relevant lesson] and would apply it by [next step]."
            }
        ],
        "technical_interview_tips": [
            "Always clarify requirements and edge cases before writing code (e.g. empty arrays, negative numbers, duplicates).",
            "Think aloud: Walk the interviewer through your thought process and brute-force approach first.",
            "State time and space complexity (Big O) proactively before and after coding your optimal solution.",
            "Test your code manually with a small example walk-through before telling the interviewer you are done."
        ]
    },

    "internship": {
        "title": "Internship Preparation & Application Strategy",
        "strategy": [
            "Check application deadlines, placement requirements, and eligibility with the employer or institution.",
            "Build relevant practical experience through projects, placements, volunteering, supervised practice, or a portfolio where appropriate.",
            "Tailor your application to the role's actual responsibilities and required qualifications.",
            "Keep evidence of work or learning that you are allowed to share, while respecting confidentiality.",
            "Reach out respectfully to professionals in the field with specific questions about their work and career path."
        ],
        "portfolio_checklist": [
            "Create a portfolio or work sample collection only when it is useful for the profession.",
            "Include examples that demonstrate relevant skills and explain your role in each piece.",
            "Use anonymized or permission-approved materials; do not share confidential work.",
            "Keep descriptions accurate and provide context for the intended audience."
        ],
        "github_optimization": [
            "Pin your top 4-6 best repositories with descriptive titles and short taglines.",
            "Write a personalized GitHub Profile README (github.com/username/username) introducing yourself and your tech stack.",
            "Make regular, clean commits with meaningful commit messages (e.g. 'fix: handle token expiry gracefully in auth middleware').",
            "Include an open-source license (e.g. MIT) in your public projects."
        ],
        "linkedin_optimization": [
            "Professional headline: Highlight your field, target role, and relevant strengths.",
            "About section: Tell your story, what you love building, and what roles you are seeking.",
            "Featured section: Share a resume, portfolio, publication, or work sample when relevant."
        ]
    }
}
