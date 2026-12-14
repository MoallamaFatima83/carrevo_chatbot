"""
Carrevo Careers Knowledge Base.
Comprehensive career guidance covering roles across tech, data, design, business, and finance.
"""

CAREERS_DATA = {
    "software_developer": {
        "id": "software_developer",
        "title": "Software Developer",
        "category": "Technology",
        "description": "Designs, codes, tests, and maintains software applications and systems across various platforms.",
        "responsibilities": [
            "Write clean, maintainable, efficient code in languages like Python, Java, or C++.",
            "Collaborate with product managers and designers to implement new software features.",
            "Debug, troubleshoot, and fix software defects in staging and production.",
            "Write unit and integration tests to ensure software reliability.",
            "Participate in agile sprints, code reviews, and technical architectural discussions."
        ],
        "required_skills": ["python", "java", "dsa", "git", "sql", "problem solving", "oop"],
        "recommended_courses": ["Data Structures & Algorithms", "Python Programming", "Java Programming", "Git & GitHub"],
        "required_tools": ["VS Code", "Git", "GitHub", "Postman", "Docker", "Terminal / CLI"],
        "beginner_entry_path": "1. Master one programming language (Python, Java, or C++). 2. Learn Data Structures & Algorithms. 3. Build 2-3 personal projects using Git. 4. Practice basic SQL and write clean code.",
        "advanced_skills": ["System Design & Distributed Systems", "Concurrency & Multithreading", "CI/CD & Cloud Deployment", "Microservices Architecture"],
        "portfolio_projects": [
            "Full-Stack Task & Project Management App with user authentication and database persistence.",
            "RESTful API service with caching, pagination, and automated test coverage.",
            "Algorithmic CLI tool solving a practical automation or data parsing challenge."
        ],
        "internship_preparation": "Solidify data structure basics (arrays, strings, hash maps, trees). Prepare a clean GitHub profile with pinned repositories having clear README documentation.",
        "interview_preparation": "Practice LeetCode Easy/Medium problems. Be ready to explain your projects using the STAR method and talk about technical tradeoffs you made.",
        "resume_guidance": "Highlight technical stack, metrics (e.g. 'reduced query latency by 35%'), and link active GitHub and live deployed demo links.",
        "related_careers": ["Frontend Developer", "Backend Developer", "Full Stack Developer", "DevOps Engineer"],
        "avg_salary_range": "₹5–15 LPA (est.)"
    },

    "frontend_developer": {
        "id": "frontend_developer",
        "title": "Frontend Developer",
        "category": "Web Development",
        "description": "Specializes in building the visual, interactive user interfaces and experiences of websites and web applications.",
        "responsibilities": [
            "Develop responsive, accessible, mobile-first web pages using HTML5, CSS3, and JavaScript/TypeScript.",
            "Build reusable UI components and client-side single-page applications using React, Vue, or Angular.",
            "Integrate frontend client with backend REST or GraphQL APIs.",
            "Optimize web application performance (load speed, Core Web Vitals, caching).",
            "Ensure cross-browser compatibility and accessibility (WCAG) compliance."
        ],
        "required_skills": ["html", "css", "javascript", "react", "typescript", "ui design", "responsive design"],
        "recommended_courses": ["HTML5 & CSS3", "Modern JavaScript (ES6+)", "React.js", "TypeScript"],
        "required_tools": ["VS Code", "Chrome DevTools", "Figma", "Git", "NPM / Vite"],
        "beginner_entry_path": "Master semantic HTML, modern CSS (Flexbox, Grid, Responsive Design), and Vanilla JavaScript before jumping into React or Next.js.",
        "advanced_skills": ["Next.js (SSR, SSG, Server Components)", "State Management (Redux Toolkit, Zustand)", "Web Performance & Core Web Vitals", "WebSockets"],
        "portfolio_projects": [
            "Responsive E-Commerce Storefront with shopping cart and category filtering.",
            "Interactive Weather Dashboard connecting to live REST API with dark mode.",
            "Productivity Kanban Board with drag-and-drop task reordering."
        ],
        "internship_preparation": "Showcase clean, mobile-responsive live websites hosted on Vercel or Netlify with public GitHub source code.",
        "interview_preparation": "Expect DOM manipulation questions, JavaScript event loop and closures, React state/lifecycle hooks, and CSS layout challenges.",
        "resume_guidance": "Put links to live deployed demo apps right at the top of your resume next to each project.",
        "related_careers": ["UI/UX Designer", "Full Stack Developer", "Mobile App Developer"],
        "avg_salary_range": "₹4–10 LPA (est.)"
    },

    "backend_developer": {
        "id": "backend_developer",
        "title": "Backend Developer",
        "category": "Software Engineering",
        "description": "Architects and maintains server-side logic, databases, APIs, authentication, and core business architecture.",
        "responsibilities": [
            "Design and build secure, scalable RESTful and GraphQL APIs.",
            "Design relational and NoSQL database schemas, write optimized SQL queries, and manage migrations.",
            "Implement secure authentication, authorization (JWT, OAuth2, RBAC), and data encryption.",
            "Monitor server health, logging, error handling, and caching (Redis).",
            "Deploy and maintain backend services in cloud environments (AWS, Docker)."
        ],
        "required_skills": ["python", "sql", "postgresql", "flask", "django", "node.js", "docker", "api design"],
        "recommended_courses": ["Python Programming", "Node.js & Express", "SQL & Relational Databases", "Docker & APIs"],
        "required_tools": ["VS Code", "Postman", "Docker", "DBeaver / pgAdmin", "Git", "Linux Terminal"],
        "beginner_entry_path": "Learn a backend language (Python or Node.js), master SQL and database modeling, and build simple REST APIs with authentication.",
        "advanced_skills": ["Microservices & Message Brokers (Kafka, RabbitMQ)", "Distributed Caching & Redis", "System Design & Load Balancing", "Kubernetes & CI/CD"],
        "portfolio_projects": [
            "Production-ready User Authentication & Authorization API with JWT, password reset, and rate limiting.",
            "E-Commerce Backend API with PostgreSQL, order transactions, and Stripe mock webhook processing.",
            "Blog or Content CMS Backend with full CRUD, search, pagination, and file uploads."
        ],
        "internship_preparation": "Be ready to design a database schema on a whiteboard and explain SQL JOINs, indexing, and REST conventions.",
        "interview_preparation": "Review HTTP status codes, SQL queries, transaction isolation, REST vs RPC, and basic system design (rate limiters, URL shorteners).",
        "resume_guidance": "Quantify backend accomplishments: 'Engineered REST API supporting 50+ endpoints with <100ms average response time.'",
        "related_careers": ["Full Stack Developer", "DevOps Engineer", "Cloud Engineer", "Database Administrator"],
        "avg_salary_range": "₹5–14 LPA (est.)"
    },

    "full_stack_developer": {
        "id": "full_stack_developer",
        "title": "Full Stack Developer",
        "category": "Software Engineering",
        "description": "Bridges frontend and backend, capable of developing complete web applications from database to user interface.",
        "responsibilities": [
            "Build complete web features end-to-end, from UI components down to database models.",
            "Develop both client-side interfaces (React, Vue) and server-side APIs (Node.js, Flask, Django).",
            "Ensure cohesive user experience, security, and performance across the whole application stack.",
            "Deploy, configure, and maintain production applications on cloud platforms."
        ],
        "required_skills": ["javascript", "typescript", "react", "node.js", "python", "sql", "html", "css", "git"],
        "recommended_courses": ["Full-Stack Web Development", "React.js", "Node.js & Express", "SQL Databases"],
        "required_tools": ["VS Code", "Git / GitHub", "Docker", "Postman", "Vercel / Cloud"],
        "beginner_entry_path": "Start with frontend fundamentals, add backend API creation, connect a database, and build cohesive end-to-end projects.",
        "advanced_skills": ["Next.js Full-Stack Architecture", "DevOps & Container Orchestration", "Database Tuning & Caching", "Security Best Practices"],
        "portfolio_projects": [
            "Social Media or Discussion Community Platform with real-time posts, comments, likes, and user profiles.",
            "SaaS Subscription Platform with dashboard, authentication, billing, and team workspaces."
        ],
        "internship_preparation": "Highlight ability to take a feature idea from concept to deployed web app independently.",
        "interview_preparation": "Practice explaining the complete request lifecycle from typing a URL in the browser to server database query and HTML/JSON response.",
        "resume_guidance": "Demonstrate full-stack versatility while highlighting whether your strongest leaning is frontend or backend.",
        "related_careers": ["Frontend Developer", "Backend Developer", "Software Developer", "DevOps Engineer"],
        "avg_salary_range": "₹6–16 LPA (est.)"
    },

    "python_developer": {
        "id": "python_developer",
        "title": "Python Developer",
        "category": "Software Engineering",
        "description": "Develops software, backends, automation scripts, and data processing solutions using the Python ecosystem.",
        "responsibilities": [
            "Build web backends using Flask, Django, or FastAPI.",
            "Write automation scripts to scrape data, process files, and integrate systems.",
            "Work with databases using ORMs like SQLAlchemy or raw SQL.",
            "Write clean, PEP 8 compliant, well-tested Python code with pytest."
        ],
        "required_skills": ["python", "flask", "django", "sql", "git", "api design", "oop"],
        "recommended_courses": ["Python Programming", "Flask & Web APIs", "SQL & Databases", "Data Structures"],
        "required_tools": ["VS Code / PyCharm", "Git", "Postman", "pip / venv", "Docker"],
        "beginner_entry_path": "Master core Python syntax, OOP, modules, and file handling. Then specialize in web development (Flask/Django) or automation.",
        "advanced_skills": ["AsyncIO concurrency", "FastAPI & Microservices", "Celery & Background Task Queues", "Pytest test-driven development"],
        "portfolio_projects": [
            "Flask/FastAPI Career Guidance or Job Board Platform with PostgreSQL database.",
            "Automated Web Scraping and Data Extraction engine with scheduling.",
            "REST API with JWT Authentication, caching, and Docker containerization."
        ],
        "internship_preparation": "Be confident with Python built-in data types (lists, dicts, sets, tuples), list comprehensions, and basic OOP.",
        "interview_preparation": "Know Python memory management, GIL (Global Interpreter Lock), generators, decorators, and basic coding problems.",
        "resume_guidance": "List specific Python libraries used (e.g. Flask, SQLAlchemy, Pandas, Requests, Pytest) and project links.",
        "related_careers": ["Backend Developer", "Data Analyst", "Data Scientist", "Machine Learning Engineer"],
        "avg_salary_range": "₹5–14 LPA (est.)"
    },

    "data_analyst": {
        "id": "data_analyst",
        "title": "Data Analyst",
        "category": "Data and Analytics",
        "description": "Collects, cleans, analyzes, and visualizes data to uncover patterns and help organizations make data-driven decisions.",
        "responsibilities": [
            "Write SQL queries to extract and transform data from relational databases and data warehouses.",
            "Clean and validate messy datasets using Excel, SQL, and Python (Pandas).",
            "Design and build executive dashboards and interactive reports in Power BI or Tableau.",
            "Perform exploratory data analysis to identify trends, outliers, and business opportunities.",
            "Present data findings clearly to non-technical business stakeholders."
        ],
        "required_skills": ["sql", "excel", "power bi", "tableau", "python", "statistics", "data visualization"],
        "recommended_courses": ["Data Analytics & BI", "SQL & Relational Databases", "Power BI", "Statistics for Data Analysis"],
        "required_tools": ["PostgreSQL / SQL Server", "Microsoft Excel", "Power BI / Tableau", "Jupyter Notebook", "Python (Pandas, Matplotlib)"],
        "beginner_entry_path": "1. Master Advanced Excel (Pivot tables, XLOOKUP). 2. Learn SQL (Joins, Aggregations, Window functions). 3. Learn Power BI or Tableau. 4. Learn basic Python for data analysis.",
        "advanced_skills": ["Advanced SQL Window Functions & CTEs", "DAX modeling in Power BI", "Statistical Hypothesis Testing (A/B testing)", "Data Warehousing (Snowflake, BigQuery)"],
        "portfolio_projects": [
            "Customer Churn & Retention Interactive Dashboard in Power BI with cohort analysis.",
            "Sales & Revenue Growth Performance Analysis using SQL queries and visualizations.",
            "Exploratory Data Analysis Report on Healthcare or Retail dataset using Python Pandas."
        ],
        "internship_preparation": "Build a clean portfolio with 3 distinct projects (one SQL-heavy, one Power BI/Tableau dashboard, one Python analysis).",
        "interview_preparation": "Expect a SQL live coding test (JOINs, GROUP BY, aggregations, subqueries), case study questions, and questions on your dashboards.",
        "resume_guidance": "Emphasize business impact: 'Identified a 14% drop in customer checkout conversion through SQL funnel analysis.'",
        "related_careers": ["Business Analyst", "Data Scientist", "Data Engineer", "Financial Analyst"],
        "avg_salary_range": "₹4–10 LPA (est.)"
    },

    "data_scientist": {
        "id": "data_scientist",
        "title": "Data Scientist",
        "category": "Data and Analytics",
        "description": "Applies statistical modeling, machine learning, and advanced computing to solve complex business problems and predict future outcomes.",
        "responsibilities": [
            "Formulate business questions into statistical hypotheses and predictive modeling tasks.",
            "Perform comprehensive feature engineering, data imputation, and exploratory data analysis.",
            "Train, evaluate, and fine-tune supervised and unsupervised machine learning models.",
            "Design, run, and interpret A/B experiments to measure feature impact.",
            "Communicate actionable predictive findings and strategic recommendations to leadership."
        ],
        "required_skills": ["python", "machine learning", "statistics", "sql", "pandas", "numpy", "scikit-learn"],
        "recommended_courses": ["Machine Learning", "Python for Data Science", "Statistics & Probability", "SQL Databases"],
        "required_tools": ["Jupyter Notebook", "Python (NumPy, Pandas, Scikit-Learn)", "Git", "SQL", "Tableau"],
        "beginner_entry_path": "Develop solid Python programming, multivariable calculus, linear algebra, probability, and standard machine learning algorithms.",
        "advanced_skills": ["Deep Learning & Neural Networks (PyTorch)", "Natural Language Processing", "MLOps & Model Deployment", "Time Series Forecasting"],
        "portfolio_projects": [
            "End-to-End Customer Loan Default Prediction model with feature importance (SHAP) and interactive web app.",
            "E-Commerce Recommender System using collaborative filtering and matrix factorization.",
            "Sentiment Analysis NLP Pipeline on product reviews with TF-IDF and classification."
        ],
        "internship_preparation": "Participate in Kaggle competitions or create original data analysis case studies with documented methodology and evaluation.",
        "interview_preparation": "Review statistical concepts (p-value, confidence intervals, central limit theorem), ML algorithms math, and live coding in Python.",
        "resume_guidance": "Focus on model validation metrics: 'Achieved 89% accuracy and 0.84 ROC-AUC on 100k+ record test dataset.'",
        "related_careers": ["Data Analyst", "Machine Learning Engineer", "AI Engineer", "Business Analyst"],
        "avg_salary_range": "₹7–18 LPA (est.)"
    },

    "ai_engineer": {
        "id": "ai_engineer",
        "title": "AI & Generative AI Engineer",
        "category": "Artificial Intelligence",
        "intro": "Builds and deploys intelligent systems, autonomous agents, and LLM-powered applications.",
        "description": "Integrates cutting-edge artificial intelligence, Large Language Models, and vector databases into production software products.",
        "responsibilities": [
            "Build Retrieval-Augmented Generation (RAG) pipelines connecting LLMs to private knowledge stores.",
            "Develop autonomous AI agents using frameworks like LangChain, LlamaIndex, or custom orchestration.",
            "Implement prompt engineering, guardrails, and model evaluation metrics.",
            "Fine-tune open-weights models (PEFT, LoRA) for specific enterprise domains.",
            "Deploy and monitor AI models for latency, hallucination, and inference costs."
        ],
        "required_skills": ["python", "generative ai", "nlp", "machine learning", "api design", "prompt engineering"],
        "recommended_courses": ["Generative AI & LLMs", "Python Programming", "Machine Learning", "NLP"],
        "required_tools": ["Python", "OpenAI / Gemini SDK", "LangChain / LlamaIndex", "ChromaDB / Pinecone", "Docker"],
        "beginner_entry_path": "Master Python, understand how LLMs and embeddings work, and build simple RAG applications before moving to multi-agent architectures.",
        "advanced_skills": ["Model Fine-Tuning (LoRA/QLoRA)", "vLLM / TensorRT-LLM inference optimization", "AI Safety & Red Teaming", "Agentic Workflows"],
        "portfolio_projects": [
            "Multimodal RAG Knowledge Assistant allowing users to search and chat with PDF manuals and charts.",
            "Autonomous Code Review AI Agent that inspects GitHub PRs, suggests fixes, and runs unit tests.",
            "Custom Domain Fine-Tuned Chatbot with evaluation benchmarks comparing baseline vs tuned model."
        ],
        "internship_preparation": "Demonstrate practical understanding of tokens, embeddings, vector similarity search, and API cost management.",
        "interview_preparation": "Be prepared to explain RAG architecture, vector search tradeoffs, prompt injection defenses, and latency mitigation techniques.",
        "resume_guidance": "Highlight production AI metrics: token efficiency, latency reduction, accuracy evaluation scores (RAGAS).",
        "related_careers": ["Machine Learning Engineer", "Data Scientist", "Software Developer", "Backend Developer"],
        "avg_salary_range": "₹8–22 LPA (est.)"
    },

    "ui_ux_designer": {
        "id": "ui_ux_designer",
        "title": "UI/UX Designer",
        "category": "Design and Creativity",
        "description": "Designs intuitive, beautiful, and accessible user interfaces and experiences for mobile, web, and desktop applications.",
        "responsibilities": [
            "Conduct user research, interviews, surveys, and competitive analyses.",
            "Create user personas, empathy maps, and end-to-end customer journey flows.",
            "Design wireframes, high-fidelity mockups, and interactive clickable prototypes in Figma.",
            "Build and maintain scalable design systems with reusable components and tokens.",
            "Perform usability testing sessions and iterate designs based on user feedback."
        ],
        "required_skills": ["figma", "ui design", "ux research", "wireframing", "prototyping", "design systems"],
        "recommended_courses": ["UI/UX Design", "Figma Mastery", "User Research & Usability Testing", "Design Systems"],
        "required_tools": ["Figma", "FigJam", "Miro", "Adobe Illustrator / Photoshop", "Notion"],
        "beginner_entry_path": "Learn visual design principles (typography, color, hierarchy), master Figma basics, and redesign existing real-world apps with detailed rationale.",
        "advanced_skills": ["Complex Figma Variables & Design Tokens", "Design Handoff & Technical Feasibility", "Micro-interactions & Motion Design", "Quantitative UX Metrics"],
        "portfolio_projects": [
            "End-to-End Mobile App Case Study: Problem discovery, user research, wireframes, prototype, and usability testing results.",
            "Complete SaaS Web Application Design System with components, variants, and dark/light modes.",
            "Redesign Case Study of an existing complex web checkout or booking experience."
        ],
        "internship_preparation": "Have an online portfolio (Behance, Dribbble, or custom website) with at least 2 in-depth case studies explaining your reasoning.",
        "interview_preparation": "Prepare a 15-minute portfolio presentation walking interviewers through one case study from problem statement to final prototype.",
        "resume_guidance": "Include direct links to your online portfolio and Figma prototype links.",
        "related_careers": ["Graphic Designer", "Frontend Developer", "Product Manager", "Web Designer"],
        "avg_salary_range": "₹4–10 LPA (est.)"
    },

    "cybersecurity_analyst": {
        "id": "cybersecurity_analyst",
        "title": "Cybersecurity Analyst",
        "category": "Computer Science and IT",
        "description": "Protects organizational computer systems, networks, and confidential data from breaches, malware, and cyberattacks.",
        "responsibilities": [
            "Monitor networks and security event logs (SIEM) for anomalous or malicious activity.",
            "Investigate security incidents, contain threats, and perform root-cause analysis.",
            "Perform vulnerability scans, assess risk severity, and coordinate patching.",
            "Implement security controls, access policies, and firewall configurations.",
            "Educate staff on cybersecurity hygiene, phishing defense, and compliance standards."
        ],
        "required_skills": ["networking", "cybersecurity", "linux", "scripting", "python", "incident response"],
        "recommended_courses": ["Cybersecurity & InfoSec", "Computer Networks", "Linux Administration", "Python for Security"],
        "required_tools": ["Wireshark", "Nmap", "Splunk / SIEM", "Linux / Kali Linux", "Burp Suite", "Metasploit"],
        "beginner_entry_path": "Understand networking (TCP/IP, ports, DNS), learn Linux command line, grasp security principles (CIA triad), and practice on TryHackMe.",
        "advanced_skills": ["Threat Hunting & Digital Forensics", "Penetration Testing & Red Teaming", "Cloud Security Architecture (AWS/Azure)", "SOC Automation (SOAR)"],
        "portfolio_projects": [
            "Home Lab Network & SIEM Setup: Configured Active Directory, Splunk, and simulated attack detection.",
            "Automated Python Port Scanner & Vulnerability Checker tool with reporting.",
            "Incident Response Case Study detailing containment and remediation of a mock ransomware attack."
        ],
        "internship_preparation": "Earn entry-level certifications like CompTIA Security+, Network+, or Google Cybersecurity Professional Certificate.",
        "interview_preparation": "Review TCP/IP handshake, OSI model layers, common attack vectors (SQLi, XSS, phishing), and incident response lifecycle.",
        "resume_guidance": "List certifications, lab experience, and hands-on tools (Wireshark, Nmap, Splunk) prominently.",
        "related_careers": ["Cloud Security Engineer", "DevOps Engineer", "Network Administrator", "Systems Administrator"],
        "avg_salary_range": "₹6–15 LPA (est.)"
    },

    "devops_engineer": {
        "id": "devops_engineer",
        "title": "DevOps Engineer",
        "category": "Infrastructure and Operations",
        "description": "Streamlines software delivery by bridging development and operations through automation, CI/CD, and cloud infrastructure.",
        "responsibilities": [
            "Build and maintain automated CI/CD deployment pipelines (GitHub Actions, GitLab CI, Jenkins).",
            "Containerize applications using Docker and orchestrate clusters with Kubernetes.",
            "Manage cloud infrastructure as code (IaC) using Terraform or CloudFormation.",
            "Set up centralized monitoring, logging, and alerting systems (Prometheus, Grafana).",
            "Ensure system high availability, disaster recovery, and infrastructure security."
        ],
        "required_skills": ["linux", "docker", "kubernetes", "ci/cd", "cloud", "scripting", "git", "python"],
        "recommended_courses": ["DevOps & CI/CD", "Docker & Kubernetes", "Linux Administration", "Cloud Computing"],
        "required_tools": ["Docker", "Kubernetes", "GitHub Actions", "Terraform", "AWS / Azure", "Prometheus & Grafana"],
        "beginner_entry_path": "Master Linux command line, learn Git version control, master Docker containers, and set up your first CI/CD pipeline.",
        "advanced_skills": ["Kubernetes Cluster Administration (CKA)", "Multi-Cloud Infrastructure as Code", "GitOps (ArgoCD)", "Zero-downtime Blue/Green & Canary deployments"],
        "portfolio_projects": [
            "Automated CI/CD Pipeline deploying a containerized web application to cloud upon Git push.",
            "Terraform Infrastructure as Code script provisioning a complete VPC, database, and autoscaling web cluster.",
            "Observability Dashboard in Grafana tracking real-time server CPU, memory, and HTTP error rates."
        ],
        "internship_preparation": "Demonstrate practical Dockerfile optimization, multi-stage builds, and automated GitHub Actions workflows.",
        "interview_preparation": "Be prepared to explain container networking, Kubernetes pods vs services, zero-downtime deployments, and troubleshooting server outages.",
        "resume_guidance": "Highlight automation wins: 'Automated manual deployment process, reducing release cycle from 3 days to 15 minutes.'",
        "related_careers": ["Cloud Engineer", "Backend Developer", "Site Reliability Engineer (SRE)", "Systems Administrator"],
        "avg_salary_range": "₹6–16 LPA (est.)"
    },
    "cloud_engineer": {
        "id": "cloud_engineer",
        "title": "Cloud Solutions & Infrastructure Engineer",
        "category": "Cloud Computing & Systems",
        "description": "Architects, deploys, and optimizes secure, scalable cloud architectures on platforms like AWS, Microsoft Azure, and Google Cloud.",
        "responsibilities": [
            "Architect and deploy cloud-native infrastructure on AWS, Azure, or GCP.",
            "Implement Cloud Security, IAM policies, VPC networking, and encryption.",
            "Optimize cloud spending, cost governance, and resource rightsizing.",
            "Design disaster recovery, backup, and high-availability multi-region architectures.",
            "Automate resource provisioning using Terraform and CloudFormation."
        ],
        "required_skills": ["aws", "azure", "gcp", "linux", "networking", "terraform", "python", "docker"],
        "recommended_courses": ["Cloud Computing", "Linux Administration", "DevOps & Docker", "Computer Networks"],
        "required_tools": ["AWS Management Console / CLI", "Terraform", "Docker", "CloudWatch", "Linux"],
        "beginner_entry_path": "Earn AWS Certified Cloud Practitioner or Azure Fundamentals (AZ-900), practice hosting web apps on EC2/S3, and configure secure IAM access.",
        "advanced_skills": ["AWS Solutions Architect Professional", "Multi-Cloud Strategy", "Serverless Architecture (Lambda / Step Functions)", "Cloud Migration Planning"],
        "portfolio_projects": [
            "Serverless REST API Architecture on AWS Lambda, API Gateway, and DynamoDB with Terraform.",
            "High-Availability Web Application across multiple Availability Zones with Auto Scaling and ALB.",
            "Cloud Security Audit and Automated Remediation Script using AWS Boto3 SDK."
        ],
        "internship_preparation": "Hold at least one associate-level cloud certification (AWS SAA or Azure AZ-104) and demonstrate Terraform code repositories.",
        "interview_preparation": "Explain Cloud shared responsibility model, VPC peering vs Transit Gateway, and designing 99.99% uptime architectures.",
        "resume_guidance": "Feature cloud certifications prominently and quantify cloud cost savings or performance improvements.",
        "related_careers": ["DevOps Engineer", "Site Reliability Engineer (SRE)", "Systems Architect", "Cybersecurity Analyst"],
        "avg_salary_range": "₹7–18 LPA (est.)"
    },
    "mobile_app_developer": {
        "id": "mobile_app_developer",
        "title": "Mobile App Developer (iOS & Android)",
        "category": "Mobile Engineering",
        "description": "Builds intuitive, responsive native or cross-platform mobile apps for millions of smartphone users on iOS and Android.",
        "responsibilities": [
            "Develop cross-platform mobile applications using Flutter or React Native.",
            "Implement responsive UI screens adhering to Material Design and Apple Human Interface Guidelines.",
            "Integrate device APIs: Camera, Geolocation, Push Notifications, and Biometric auth.",
            "Manage offline data persistence using SQLite, Hive, or Room/CoreData.",
            "Publish and maintain releases on Google Play Store and Apple App Store."
        ],
        "required_skills": ["flutter", "dart", "react native", "typescript", "sqlite", "rest apis", "git", "ui design"],
        "recommended_courses": ["Flutter & Dart", "React Native", "TypeScript", "UI/UX Design"],
        "required_tools": ["VS Code", "Android Studio", "Xcode", "Postman", "Firebase Console"],
        "beginner_entry_path": "Learn Dart and Flutter (or TypeScript and React Native), build 3 responsive apps, test on real devices, and publish an app to the Play Store.",
        "advanced_skills": ["Native iOS/Android Bridge modules", "Advanced State Architecture (Bloc / Clean Architecture)", "In-App Purchases & Subscriptions", "Performance Profiling (60 FPS rendering)"],
        "portfolio_projects": [
            "Production Habit Tracker published to Google Play Store with 4.8-star reviews.",
            "Real-Time E-Commerce Mobile App with Stripe Checkout, Push Notifications, and Offline Caching.",
            "Fitness Route GPS Tracker with Live Map Drawing and Apple HealthKit / Google Fit Sync."
        ],
        "internship_preparation": "Have at least 1 working app APK/IPA or TestFlight link that interviewers can install and test on their own phones.",
        "interview_preparation": "Explain state management patterns, app lifecycle transitions (foreground/background), and memory leak prevention in mobile apps.",
        "resume_guidance": "Link directly to app store listings or GitHub demo videos in the project section.",
        "related_careers": ["Frontend Developer", "Full Stack Developer", "UI/UX Designer", "Software Engineer"],
        "avg_salary_range": "₹5–14 LPA (est.)"
    },
    "qa_test_engineer": {
        "id": "qa_test_engineer",
        "title": "QA Automation & Test Engineer",
        "category": "Quality Assurance & Software Testing",
        "description": "Ensures software quality, reliability, and security through automated test suites, regression testing, and performance benchmarking.",
        "responsibilities": [
            "Write automated end-to-end tests using Cypress, Playwright, or Selenium.",
            "Design API automated test suites using Postman, Newman, and Pytest / Supertest.",
            "Perform performance and load testing using JMeter or k6.",
            "Integrate automated test runs into CI/CD pipelines to block regressions.",
            "Log clear, reproducible bug reports with reproduction steps and stack traces."
        ],
        "required_skills": ["python", "javascript", "selenium", "cypress", "playwright", "pytest", "sql", "git"],
        "recommended_courses": ["Software Testing & QA", "Python", "JavaScript", "REST APIs"],
        "required_tools": ["Playwright", "Cypress", "Postman", "JMeter", "Jira", "GitHub Actions"],
        "beginner_entry_path": "Learn software testing principles (unit, integration, e2e, regression), write automated API tests in Postman, and build your first browser automation suite with Playwright.",
        "advanced_skills": ["Distributed Load Testing (k6 / Locust)", "Security Dynamic Testing (DAST)", "BDD Frameworks (Cucumber / Behave)", "Test Data Management & Mock Servers"],
        "portfolio_projects": [
            "Comprehensive Automated End-to-End Test Suite for an E-Commerce Site using Playwright and TypeScript.",
            "Automated API Regression Test Framework with Pytest and Allure HTML reporting in CI/CD.",
            "High-Concurrency Performance Benchmark Report using k6 simulating 10,000 concurrent users."
        ],
        "internship_preparation": "Demonstrate a GitHub repo with Playwright/Cypress tests that run automatically on every pull request.",
        "interview_preparation": "Explain the testing pyramid (Unit > Integration > E2E), how to handle flaky tests, and writing test cases for edge cases.",
        "resume_guidance": "Highlight test coverage increases (e.g. 'boosted automated test coverage from 30% to 85%, cutting production defects by 40%').",
        "related_careers": ["Software Developer", "DevOps Engineer", "Backend Developer"],
        "avg_salary_range": "₹4–10 LPA (est.)"
    },
    "database_administrator": {
        "id": "database_administrator",
        "title": "Database Administrator (DBA)",
        "category": "Databases & Data Management",
        "description": "Designs, optimizes, secures, and maintains mission-critical enterprise database systems with high availability and fast query throughput.",
        "responsibilities": [
            "Install, configure, patch, and maintain PostgreSQL, MySQL, and Oracle database servers.",
            "Perform query tuning, index optimization, and execution plan analysis (EXPLAIN ANALYZE).",
            "Design backup, point-in-time recovery (PITR), and disaster recovery plans.",
            "Set up database replication (streaming replication, read replicas) and failover clusters.",
            "Enforce database security, user privileges, encryption at rest, and audit logging."
        ],
        "required_skills": ["sql", "postgresql", "mysql", "database design", "indexing", "linux", "bash", "backup & recovery"],
        "recommended_courses": ["SQL & Relational Databases", "PostgreSQL Administration", "Linux Administration", "Python"],
        "required_tools": ["pgAdmin", "DBeaver", "pyscopg2", "pg_stat_statements", "Percona Toolkit"],
        "beginner_entry_path": "Master complex SQL queries, database normalization (1NF-3NF), indexing strategies, and PostgreSQL installation and configuration on Linux.",
        "advanced_skills": ["Connection Pooling (PgBouncer)", "Database Sharding & Partitioning", "High-Availability Clustering (Patroni)", "Automated Failover Orchestration"],
        "portfolio_projects": [
            "PostgreSQL High-Availability Cluster with Streaming Replication and Automatic Failover.",
            "Database Query Optimization Benchmark demonstrating 10x query speedup using compound indexes and partitioning.",
            "Automated Automated Backup & Point-In-Time-Recovery Verification Script on AWS S3."
        ],
        "internship_preparation": "Demonstrate strong Linux CLI command of PostgreSQL tools (psql, pg_dump, pg_restore, pg_upgrade).",
        "interview_preparation": "Explain ACID properties, transaction isolation levels (Read Committed vs Serializable), and how to troubleshoot slow queries.",
        "resume_guidance": "Highlight zero data loss track record, backup testing, and specific performance gains (e.g. 'reduced p99 query latency from 800ms to 45ms').",
        "related_careers": ["Data Engineer", "Backend Developer", "Cloud Engineer", "Data Analyst"],
        "avg_salary_range": "₹5–12 LPA (est.)"
    },
    "product_manager": {
        "id": "product_manager",
        "title": "Technical Product Manager (PM)",
        "category": "Product & Technology Management",
        "description": "Defines product strategy, leads cross-functional teams of engineers and designers, and delivers high-impact software products.",
        "responsibilities": [
            "Define product vision, strategy, roadmap, and quarterly OKRs.",
            "Conduct customer discovery interviews and translate user pain points into product requirements (PRDs).",
            "Collaborate closely with engineering and design leads to prioritize sprint backlogs.",
            "Analyze product usage metrics (DAU/MAU, retention, funnel drop-off) to guide feature iterations.",
            "Lead Go-To-Market launches with marketing, sales, and customer support teams."
        ],
        "required_skills": ["product strategy", "user research", "agile", "roadmapping", "sql", "data analytics", "communication", "wireframing"],
        "recommended_courses": ["Project & Product Management", "UI/UX Design", "Data Analytics", "Communication Skills"],
        "required_tools": ["Jira", "Notion", "Mixpanel / Amplitude", "Figma", "Google Analytics"],
        "beginner_entry_path": "Gain software engineering or business analysis experience, lead a side project from ideation to launch, and write comprehensive PRDs.",
        "advanced_skills": ["Growth Product Experimentation (A/B testing)", "Product-Led Growth (PLG) Strategy", "Pricing & Monetization Modeling", "Executive Stakeholder Alignment"],
        "portfolio_projects": [
            "Complete Product Requirement Document (PRD) with User Stories, Wireframes, and Success Metrics.",
            "A/B Testing Experiment Design and Statistical Significance Analysis for an Onboarding Funnel.",
            "Competitive Market Analysis and Strategic Product Roadmap for a B2B SaaS Solution."
        ],
        "internship_preparation": "Create a teardown of a popular app highlighting usability issues, feature recommendations, and projected business impact.",
        "interview_preparation": "Master product design questions ('Design an alarm clock for the blind'), metrics questions ('How would you measure success for Instagram Stories?'), and behavioral leadership.",
        "resume_guidance": "Quantify outcomes: 'Launched self-service onboarding flow, increasing 30-day user retention by 28% and generating ₹2 Cr ARR.'",
        "related_careers": ["UI/UX Designer", "Software Developer", "Data Analyst", "Business Analyst"],
        "avg_salary_range": "₹8–22 LPA (est.)"
    }
}
