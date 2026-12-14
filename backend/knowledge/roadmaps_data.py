"""
Carrevo Roadmaps Knowledge Base.
Step-by-step career and skill learning roadmaps with milestones, practice projects,
skill requirements, and progression levels.
"""

ROADMAPS_DATA = {
    "python_developer": {
        "career": "Python Developer",
        "title": "Python Developer Learning Roadmap",
        "category": "Programming & Backend",
        "estimated_duration": "4-6 months",
        "summary": "From absolute beginner to job-ready Python engineer capable of building web backends, automation scripts, and scalable APIs.",
        "steps": [
            {
                "step": 1,
                "skill": "python fundamentals",
                "phase": "Beginner Foundations",
                "topics": ["Variables, data types (int, float, str, bool)", "Operators and control structures (if/elif/else)", "Loops (for, while)", "Functions, scope, and return values", "Lists, dictionaries, tuples, and sets"],
                "required_tools": ["Python 3.12+", "VS Code", "Terminal"],
                "practice_project": "Build an Interactive Student Gradebook & Calculator",
                "estimated_time": "2 weeks"
            },
            {
                "step": 2,
                "skill": "data structures & oop",
                "phase": "Core Programming",
                "topics": ["Classes and Objects", "Encapsulation, Inheritance, Polymorphism", "Special methods (__init__, __str__, __repr__)", "List and dictionary comprehensions", "File handling and CSV/JSON processing"],
                "required_tools": ["VS Code", "Git", "GitHub"],
                "practice_project": "Build a Command-Line Bank Account & Transaction System",
                "estimated_time": "3 weeks"
            },
            {
                "step": 3,
                "skill": "sql & databases",
                "phase": "Data Persistence",
                "topics": ["Relational database concepts", "SQL queries (SELECT, INSERT, UPDATE, DELETE)", "JOINS and aggregations", "Connecting Python to PostgreSQL with psycopg2 / SQLAlchemy", "Database normalization"],
                "required_tools": ["PostgreSQL", "pgAdmin or DBeaver", "SQLAlchemy"],
                "practice_project": "Build a Database-Backed Inventory & Sales Tracker",
                "estimated_time": "2 weeks"
            },
            {
                "step": 4,
                "skill": "web frameworks (flask or django)",
                "phase": "Web & API Development",
                "topics": ["HTTP methods (GET, POST, PUT, DELETE)", "Routing, request handling, JSON responses", "Flask or Django project structure", "RESTful API conventions", "Authentication with JWT & Password Hashing"],
                "required_tools": ["Flask / FastAPI", "Postman", "python-dotenv"],
                "practice_project": "Build a Secure REST API for a Career Guidance or Job Portal",
                "estimated_time": "4 weeks"
            },
            {
                "step": 5,
                "skill": "testing & quality assurance",
                "phase": "Professional Engineering",
                "topics": ["Unit testing with pytest", "Mocking external services and APIs", "Test coverage measurement", "Error handling and custom exceptions", "PEP 8 styling & linters (flake8, black)"],
                "required_tools": ["pytest", "pytest-cov", "black"],
                "practice_project": "Write comprehensive unit & integration test suite for your REST API",
                "estimated_time": "2 weeks"
            },
            {
                "step": 6,
                "skill": "deployment & devops basics",
                "phase": "Cloud & Production",
                "topics": ["Virtual environments and pip freeze", "Dockerizing Python applications", "Environment variables security (.env)", "Deploying to Render, Railway, or AWS", "CI/CD basics with GitHub Actions"],
                "required_tools": ["Docker", "GitHub Actions", "Cloud Hosting"],
                "practice_project": "Containerize and deploy your REST API live with automated GitHub Actions testing",
                "estimated_time": "2 weeks"
            }
        ],
        "portfolio_projects": [
            "Full-Stack Web Application (Flask/FastAPI + PostgreSQL + React or HTML/CSS)",
            "Web Scraping & Automated Data Pipeline with scheduling",
            "Multi-user REST API with role-based access control and rate limiting"
        ],
        "interview_prep": [
            "Review Python memory management, GIL, mutability, and decorators.",
            "Practice 50 Easy/Medium LeetCode problems in Python.",
            "Prepare to explain database schema design and REST API architecture."
        ],
        "resume_guidance": "Highlight production frameworks (Flask/FastAPI), SQL database integration, testing with pytest, and live deployed links."
    },

    "frontend_developer": {
        "career": "Frontend Developer",
        "title": "Frontend Developer Learning Roadmap",
        "category": "Web Development",
        "estimated_duration": "4-6 months",
        "summary": "Master semantic HTML, responsive CSS, modern JavaScript, and React to build responsive, accessible web interfaces.",
        "steps": [
            {
                "step": 1,
                "skill": "html5 semantic markup",
                "phase": "Web Foundations",
                "topics": ["Semantic elements (header, nav, main, article, section, footer)", "Forms, input types, and client-side validation", "Accessibility principles (ARIA, alt tags, tab index)", "SEO basics and meta tags"],
                "required_tools": ["VS Code", "Chrome / Firefox DevTools"],
                "practice_project": "Build an Accessible, Semantic Multi-page Personal Portfolio",
                "estimated_time": "2 weeks"
            },
            {
                "step": 2,
                "skill": "css3 & responsive design",
                "phase": "Visual Styling",
                "topics": ["Box model, specificity, and cascading", "Flexbox layout system in depth", "CSS Grid 2D layouts", "Media queries and mobile-first design", "CSS Variables and animations"],
                "required_tools": ["VS Code", "Figma viewer"],
                "practice_project": "Build a Fully Responsive Product Landing Page with Dark/Light Mode",
                "estimated_time": "3 weeks"
            },
            {
                "step": 3,
                "skill": "javascript (es6+)",
                "phase": "Dynamic Interactivity",
                "topics": ["DOM manipulation and event listeners", "Arrow functions, destructuring, spread/rest", "Array methods (map, filter, reduce)", "Asynchronous JS: Promises, async/await, Fetch API", "Local storage and session storage"],
                "required_tools": ["VS Code", "Browser DevTools Console & Network tab"],
                "practice_project": "Build an Interactive Weather Dashboard with Live API Calls",
                "estimated_time": "4 weeks"
            },
            {
                "step": 4,
                "skill": "react.js components & state",
                "phase": "Modern UI Framework",
                "topics": ["JSX syntax and component hierarchy", "Props and unidirectional data flow", "useState, useEffect, and custom hooks", "Handling forms and conditional rendering", "React Router for single page navigation"],
                "required_tools": ["Vite", "Node.js / npm", "React Developer Tools"],
                "practice_project": "Build an E-Commerce Catalog with Shopping Cart & Checkout Flow",
                "estimated_time": "4 weeks"
            },
            {
                "step": 5,
                "skill": "typescript & state management",
                "phase": "Enterprise Scalability",
                "topics": ["TypeScript types, interfaces, and generics in React", "Global state management (Zustand or Redux Toolkit)", "Tailwind CSS utility-first styling", "Consuming REST APIs and handling error states"],
                "required_tools": ["TypeScript", "Tailwind CSS", "Zustand"],
                "practice_project": "Build a Collaborative Kanban Board with Drag & Drop and Local Persistence",
                "estimated_time": "3 weeks"
            },
            {
                "step": 6,
                "skill": "production optimization & deployment",
                "phase": "Ship to Production",
                "topics": ["Web performance and Core Web Vitals", "Lighthouse audit optimization", "Git workflow and branching", "Deploying to Vercel or Netlify", "Continuous Integration on PRs"],
                "required_tools": ["Vercel", "Lighthouse", "Git / GitHub"],
                "practice_project": "Audit, optimize to 95+ Lighthouse score, and deploy all portfolio apps live",
                "estimated_time": "2 weeks"
            }
        ],
        "portfolio_projects": [
            "Responsive E-Commerce Store with Filter, Search, and Cart (React + Tailwind)",
            "Productivity Suite / Kanban Task Board with animations",
            "Interactive Data Visualizer / Dashboard consuming public APIs"
        ],
        "interview_prep": [
            "Review JavaScript closures, hoisting, event bubbling, and async execution.",
            "Understand React reconciliation, Virtual DOM, and hook dependency arrays.",
            "Live code a responsive component layout from an image mockup."
        ],
        "resume_guidance": "Include clickable live URLs for every project on your resume, alongside GitHub repository links."
    },

    "data_analyst": {
        "career": "Data Analyst",
        "title": "Data Analyst Learning Roadmap",
        "category": "Data and Analytics",
        "estimated_duration": "4-5 months",
        "summary": "Master Excel, SQL, Business Intelligence dashboards (Power BI / Tableau), and Python data analysis to drive business decisions.",
        "steps": [
            {
                "step": 1,
                "skill": "advanced excel & spreadsheet analysis",
                "phase": "Spreadsheet Foundations",
                "topics": ["Formulas (XLOOKUP, INDEX/MATCH, SUMIFS, COUNTIFS)", "Pivot tables, slicers, and summary views", "Data validation, conditional formatting, and error handling", "Basic financial and business metrics"],
                "required_tools": ["Microsoft Excel or Google Sheets"],
                "practice_project": "Build a Dynamic Financial Model & Monthly Revenue Summary Spreadsheet",
                "estimated_time": "2 weeks"
            },
            {
                "step": 2,
                "skill": "sql for data analysis",
                "phase": "Data Querying & Extraction",
                "topics": ["SELECT, WHERE, ORDER BY, GROUP BY, HAVING", "JOINS (INNER, LEFT, RIGHT, FULL OUTER)", "Subqueries and Common Table Expressions (WITH)", "Window functions (ROW_NUMBER, RANK, DENSE_RANK, LAG, LEAD)", "Data aggregation and grouping sets"],
                "required_tools": ["PostgreSQL / MySQL", "DBeaver"],
                "practice_project": "Write SQL Queries to Analyze Customer Retention, Churn, and LTV on 50k+ records",
                "estimated_time": "4 weeks"
            },
            {
                "step": 3,
                "skill": "business intelligence & dashboards (power bi / tableau)",
                "phase": "Visual Analytics",
                "topics": ["Data modeling (Star Schema, Fact vs Dimension tables)", "Building interactive dashboards with KPI cards and slicers", "DAX calculations in Power BI (CALCULATE, RELATED, Time Intelligence)", "Data storytelling and visual hierarchy"],
                "required_tools": ["Power BI Desktop or Tableau Public"],
                "practice_project": "Create an Executive Sales & Operations Dashboard for a Retail Chain",
                "estimated_time": "3 weeks"
            },
            {
                "step": 4,
                "skill": "python for data analysis (pandas & numpy)",
                "phase": "Programmatic Analysis",
                "topics": ["NumPy arrays and vectorized calculations", "Pandas DataFrames (filtering, grouping, merging, cleaning)", "Handling missing values and data type conversions", "Visualizing trends with Matplotlib and Seaborn"],
                "required_tools": ["Jupyter Notebook", "Python (Pandas, Matplotlib)"],
                "practice_project": "Perform Exploratory Data Analysis (EDA) on a Healthcare or HR Dataset",
                "estimated_time": "3 weeks"
            },
            {
                "step": 5,
                "skill": "statistics & business metrics",
                "phase": "Analytical Rigor",
                "topics": ["Descriptive statistics (mean, median, standard deviation)", "Probability distributions and normal distribution", "Hypothesis testing and A/B test analysis (p-values, t-test)", "Customer Acquisition Cost (CAC) and Lifetime Value (LTV) formulas"],
                "required_tools": ["Jupyter / Excel"],
                "practice_project": "Analyze A/B Test Experiment Results to Determine Feature Launch Decision",
                "estimated_time": "2 weeks"
            },
            {
                "step": 6,
                "skill": "portfolio & presentation",
                "phase": "Job Preparation",
                "topics": ["Writing business-focused case study reports", "Publishing interactive dashboards to NovyPro / GitHub", "Documenting SQL scripts and analytical insights", "Mock interview presentation"],
                "required_tools": ["GitHub", "NovyPro / Tableau Public", "LinkedIn"],
                "practice_project": "Assemble 3 Polished Portfolio Projects with Video Walkthroughs",
                "estimated_time": "2 weeks"
            }
        ],
        "portfolio_projects": [
            "Customer Churn & Cohort Analysis Dashboard (Power BI / Tableau + SQL)",
            "E-Commerce Sales Growth & Product Funnel SQL Analysis",
            "Exploratory Data Analysis Python Notebook on Kaggle / GitHub"
        ],
        "interview_prep": [
            "Practice SQL coding tests on LeetCode / StrataScratch (medium level).",
            "Be prepared to explain business recommendations derived from data.",
            "Understand the difference between correlation and causation."
        ],
        "resume_guidance": "Quantify outcomes: 'Discovered $45k in annual billing leakages through SQL reconciliation queries.'"
    },

    "full_stack_developer": {
        "career": "Full Stack Developer",
        "title": "Full Stack Developer Learning Roadmap",
        "category": "Software Engineering",
        "estimated_duration": "6-8 months",
        "summary": "Comprehensive path covering frontend UI, backend APIs, relational databases, authentication, and cloud deployment.",
        "steps": [
            {
                "step": 1,
                "skill": "html, css, and javascript fundamentals",
                "phase": "Web Foundations",
                "topics": ["Semantic HTML5", "Responsive CSS3 (Flexbox & Grid)", "JavaScript ES6+ and DOM manipulation", "Async/Await and REST API consumption"],
                "required_tools": ["VS Code", "Git", "Browser DevTools"],
                "practice_project": "Build a Responsive Personal Portfolio and Interactive Tool",
                "estimated_time": "4 weeks"
            },
            {
                "step": 2,
                "skill": "frontend framework (react)",
                "phase": "Client-Side Engineering",
                "topics": ["React component architecture", "State management with useState and useContext", "Client-side routing with React Router", "Consuming APIs and handling loading/error states"],
                "required_tools": ["React", "Vite", "Tailwind CSS"],
                "practice_project": "Build a Single Page Application (SPA) with Filtering & Cart",
                "estimated_time": "4 weeks"
            },
            {
                "step": 3,
                "skill": "backend development (node.js/express or python/flask)",
                "phase": "Server-Side Engineering",
                "topics": ["HTTP request lifecycle and status codes", "Building RESTful endpoints (GET, POST, PUT, DELETE)", "Middleware, error handling, and request validation", "Environment variables and secret management"],
                "required_tools": ["Node.js / Express or Python / Flask", "Postman"],
                "practice_project": "Build a Full CRUD REST API with Input Validation",
                "estimated_time": "4 weeks"
            },
            {
                "step": 4,
                "skill": "databases & orm (postgresql)",
                "phase": "Data Persistence",
                "topics": ["Relational database modeling and normalization", "Writing SQL queries, constraints, and indexes", "Connecting backend to PostgreSQL using an ORM or driver", "Transactions and database migrations"],
                "required_tools": ["PostgreSQL", "pgAdmin / DBeaver"],
                "practice_project": "Connect Backend API to PostgreSQL with Automated Migrations",
                "estimated_time": "3 weeks"
            },
            {
                "step": 5,
                "skill": "authentication & security",
                "phase": "Application Security",
                "topics": ["Password hashing with bcrypt or scrypt", "JWT token generation, verification, and revocation", "Protected routes on frontend and backend", "CORS, rate limiting, and SQL injection prevention"],
                "required_tools": ["PyJWT / jsonwebtoken", "flask-limiter / rate-limiter"],
                "practice_project": "Implement Complete Multi-User Auth System with Protected Dashboards",
                "estimated_time": "2 weeks"
            },
            {
                "step": 6,
                "skill": "full-stack integration & deployment",
                "phase": "Cloud & CI/CD",
                "topics": ["Connecting React frontend with Flask/Node backend", "Docker containerization for frontend and backend", "Deploying database to cloud (Supabase/Neon/Render)", "Setting up GitHub Actions CI pipeline"],
                "required_tools": ["Docker", "Vercel / Render", "GitHub Actions"],
                "practice_project": "Deploy Complete Full-Stack Web Platform Live to the Web",
                "estimated_time": "3 weeks"
            }
        ],
        "portfolio_projects": [
            "Complete SaaS Web Application with user auth, billing/credits, and database.",
            "Real-time Collaborative Task Board or Chat Application.",
            "E-Commerce Platform with product search, cart, and order history."
        ],
        "interview_prep": [
            "Explain full request-response cycle from DNS lookup to database write.",
            "Compare SQL vs NoSQL database architectures and tradeoffs.",
            "Explain security best practices for JWT storage and token refresh."
        ],
        "resume_guidance": "Showcase end-to-end responsibility and include live links to deployed projects."
    },

    "cybersecurity_analyst": {
        "career": "Cybersecurity Analyst",
        "title": "Cybersecurity Analyst Learning Roadmap",
        "category": "Cybersecurity & IT",
        "estimated_duration": "5-6 months",
        "summary": "Master computer networks, Linux administration, threat analysis, SIEM tools, and security incident response.",
        "steps": [
            {
                "step": 1,
                "skill": "computer networking fundamentals",
                "phase": "Network Security",
                "topics": ["TCP/IP and OSI model 7 layers", "IP addressing, subnets, and routing", "DNS, DHCP, HTTP/HTTPS, SSL/TLS", "Common ports and protocols (22, 53, 80, 443, 3389)"],
                "required_tools": ["Wireshark", "Packet Tracer", "Command Line"],
                "practice_project": "Capture and Analyze Network Packets in Wireshark",
                "estimated_time": "3 weeks"
            },
            {
                "step": 2,
                "skill": "linux administration & scripting",
                "phase": "Operating Systems & Automation",
                "topics": ["Linux directory structure, navigation, and file permissions", "User management and sudo privileges", "Process management, cron jobs, and system logs (/var/log)", "Bash scripting and Python basics for security"],
                "required_tools": ["Ubuntu Linux / Kali Linux", "Terminal", "Bash"],
                "practice_project": "Write a Python Script to Parse Server Auth Logs and Alert on Failed Logins",
                "estimated_time": "3 weeks"
            },
            {
                "step": 3,
                "skill": "threats, vulnerabilities & defense",
                "phase": "Security Operations",
                "topics": ["CIA Triad and defense-in-depth principles", "OWASP Top 10 web vulnerabilities (SQLi, XSS, CSRF)", "Malware types (ransomware, trojans, spyware)", "Firewalls, IDS/IPS (Suricata, Snort), and antivirus"],
                "required_tools": ["Nmap", "Burp Suite", "TryHackMe"],
                "practice_project": "Perform a Vulnerability Scan on a Local Virtual Machine with Nmap",
                "estimated_time": "4 weeks"
            },
            {
                "step": 4,
                "skill": "siem & security monitoring",
                "phase": "Incident Detection",
                "topics": ["Security Information and Event Management (SIEM) architecture", "Ingesting and indexing Windows Event Logs and Syslog in Splunk", "Writing search queries to detect suspicious activity", "Creating security alerts and dashboards"],
                "required_tools": ["Splunk / Elastic SIEM", "Windows Event Viewer"],
                "practice_project": "Build a Home Lab SIEM in Splunk to Detect Simulated Brute Force Attacks",
                "estimated_time": "4 weeks"
            },
            {
                "step": 5,
                "skill": "incident response & digital forensics",
                "phase": "Incident Handling",
                "topics": ["NIST Incident Response Lifecycle (Preparation, Detection, Containment, Eradication, Recovery, Lessons Learned)", "Memory forensics basics and disk imaging", "Root cause analysis and incident documentation"],
                "required_tools": ["Autopsy / FTK Imager", "Volatility"],
                "practice_project": "Author a Complete Incident Response Post-Mortem Report for a Simulated Breach",
                "estimated_time": "3 weeks"
            },
            {
                "step": 6,
                "skill": "certifications & career preparation",
                "phase": "Professional Credentialing",
                "topics": ["CompTIA Security+ or Google Cybersecurity Certificate prep", "Resume tailoring for SOC Analyst tier 1 roles", "Technical interview scenario practice"],
                "required_tools": ["Security+ Practice Exams", "LinkedIn"],
                "practice_project": "Complete 30 TryHackMe SOC Analyst Path Rooms and Document Findings",
                "estimated_time": "3 weeks"
            }
        ],
        "portfolio_projects": [
            "Home Lab SIEM & Active Directory Attack Simulation Documentation",
            "Python Automated Port Scanner and Network Diagnostic Tool",
            "Comprehensive Vulnerability Assessment and Remediation Report"
        ],
        "interview_prep": [
            "Explain TCP 3-way handshake and SSL/TLS certificate exchange.",
            "Describe the 6 phases of the NIST incident response framework.",
            "Explain how you would handle an alert for potential ransomware on an employee workstation."
        ],
        "resume_guidance": "Highlight hands-on tools (Splunk, Wireshark, Nmap, Kali Linux) and certifications (CompTIA Security+)."
    },
    "backend_developer": {
        "career": "Backend Developer",
        "title": "Complete Backend Developer Roadmap",
        "category": "Web & Server Engineering",
        "estimated_duration": "4-6 months",
        "summary": "Master server-side architecture, relational and NoSQL databases, REST and GraphQL APIs, asynchronous queues, caching, and containerized deployment.",
        "steps": [
            {
                "step": 1,
                "skill": "server runtime & language mastery",
                "phase": "Foundations",
                "topics": ["Python (Flask/FastAPI/Django) or Node.js (Express/NestJS)", "Async programming & event loop", "OOP and Clean Code design patterns"],
                "required_tools": ["Python 3.12+ or Node.js 20+", "VS Code", "Postman"],
                "practice_project": "Build a REST API for a Library Management System with Input Validation",
                "estimated_time": "3 weeks"
            },
            {
                "step": 2,
                "skill": "databases & data modeling",
                "phase": "Data Layer",
                "topics": ["Relational modeling with PostgreSQL", "Indexing, joins, transactions, and ACID properties", "NoSQL with MongoDB & Redis caching"],
                "required_tools": ["PostgreSQL", "pgAdmin / DBeaver", "Redis"],
                "practice_project": "Design an E-Commerce Database Schema with Migrations, Indexing, and Complex Queries",
                "estimated_time": "3 weeks"
            },
            {
                "step": 3,
                "skill": "authentication & api security",
                "phase": "Security & Auth",
                "topics": ["JWT & session-based authentication", "Password hashing with bcrypt/argon2", "OAuth2 & social login", "Rate limiting, CORS, and OWASP top 10"],
                "required_tools": ["Flask-JWT-Extended or Passport.js", "Postman"],
                "practice_project": "Build a Secure Multi-Tenant Authentication & Role-Based Access Control (RBAC) Service",
                "estimated_time": "2 weeks"
            },
            {
                "step": 4,
                "skill": "caching, queues & microservices",
                "phase": "Scalability",
                "topics": ["In-memory caching with Redis", "Background tasks & message queues (Celery / RabbitMQ / BullMQ)", "Microservices communication & webhooks"],
                "required_tools": ["Redis", "RabbitMQ / Celery"],
                "practice_project": "Build an Async Email & PDF Report Generation Queue Worker with Progress Tracking",
                "estimated_time": "3 weeks"
            },
            {
                "step": 5,
                "skill": "containerization & cloud deployment",
                "phase": "DevOps & Cloud",
                "topics": ["Docker & multi-stage Dockerfiles", "Docker Compose for multi-container apps", "Deploying to AWS/Render/DigitalOcean with Nginx and SSL"],
                "required_tools": ["Docker", "Docker Compose", "AWS EC2 / DigitalOcean", "Certbot"],
                "practice_project": "Containerize the Entire Backend Stack (App, Postgres, Redis) with Docker Compose and Nginx Reverse Proxy",
                "estimated_time": "3 weeks"
            },
            {
                "step": 6,
                "skill": "automated testing & observability",
                "phase": "Production Readiness",
                "topics": ["Unit and integration testing (Pytest / Jest)", "API mocking and test fixtures", "Logging, health checks, and monitoring (Prometheus / Grafana)"],
                "required_tools": ["Pytest / Jest", "Sentry", "GitHub Actions"],
                "practice_project": "Set Up Full CI/CD Pipeline on GitHub Actions with Automated Test Runs and Zero-Downtime Deployment",
                "estimated_time": "2 weeks"
            }
        ],
        "portfolio_projects": [
            "Production-Grade Microservices API Gateway with Rate Limiting and JWT Verification",
            "Real-Time Chat & Notification Server with WebSockets, Redis Pub/Sub, and PostgreSQL",
            "High-Throughput Financial Ledger API with Strict ACID Transactions and Audit Logging"
        ],
        "interview_prep": [
            "Explain how database indexes work (B-Trees) and when indexing hurts performance.",
            "Compare monolithic vs microservices architectures and when to transition between them.",
            "How do you handle race conditions when two users purchase the last item simultaneously?"
        ],
        "resume_guidance": "Highlight database design, API latency improvements, caching strategies, and hands-on tools (PostgreSQL, Docker, Redis, Nginx)."
    },
    "data_scientist": {
        "career": "Data Scientist",
        "title": "Complete Data Scientist Roadmap",
        "category": "Data Science & Artificial Intelligence",
        "estimated_duration": "5-7 months",
        "summary": "Master data wrangling, statistical inference, machine learning algorithms, deep learning, NLP, and deploying predictive models to production.",
        "steps": [
            {
                "step": 1,
                "skill": "python for data science & mathematics",
                "phase": "Mathematical Foundations",
                "topics": ["NumPy array computations and linear algebra", "Pandas data wrangling, filtering, and aggregation", "Probability, descriptive & inferential statistics, hypothesis testing"],
                "required_tools": ["Python 3.12+", "Jupyter Notebook", "Pandas", "NumPy"],
                "practice_project": "Perform Comprehensive Statistical EDA and Hypothesis Testing on a Healthcare Dataset",
                "estimated_time": "4 weeks"
            },
            {
                "step": 2,
                "skill": "data visualization & storytelling",
                "phase": "Exploratory Analysis",
                "topics": ["Visual analytics with Matplotlib and Seaborn", "Interactive dashboards with Plotly and Streamlit", "Feature engineering, imputation, and outlier detection"],
                "required_tools": ["Matplotlib", "Seaborn", "Plotly", "Streamlit"],
                "practice_project": "Build an Interactive Customer Churn Analytics Dashboard in Streamlit",
                "estimated_time": "3 weeks"
            },
            {
                "step": 3,
                "skill": "machine learning algorithms",
                "phase": "Predictive Modeling",
                "topics": ["Supervised learning: Linear/Logistic Regression, Decision Trees, Random Forests, XGBoost", "Unsupervised learning: K-Means, PCA, Hierarchical clustering", "Cross-validation, hyperparameter tuning, ROC-AUC, F1-score"],
                "required_tools": ["Scikit-Learn", "XGBoost", "LightGBM"],
                "practice_project": "Build an End-to-End Credit Risk Default Prediction Model with Imbalanced Class Handling",
                "estimated_time": "4 weeks"
            },
            {
                "step": 4,
                "skill": "deep learning & neural networks",
                "phase": "Advanced Modeling",
                "topics": ["PyTorch fundamentals: Tensors, autograd, Dataset/DataLoader", "Feedforward Neural Networks, CNNs for computer vision", "Transfer learning with pre-trained models (ResNet, EfficientNet)"],
                "required_tools": ["PyTorch", "Torchvision", "Google Colab GPU"],
                "practice_project": "Build a Medical Image Classifier using Transfer Learning in PyTorch with 95%+ Accuracy",
                "estimated_time": "4 weeks"
            },
            {
                "step": 5,
                "skill": "nlp & modern language models",
                "phase": "Text & Sequence Modeling",
                "topics": ["Text preprocessing, TF-IDF, Word2Vec embeddings", "Hugging Face Transformers (BERT, RoBERTa, T5)", "Fine-tuning models for sentiment analysis and text classification"],
                "required_tools": ["Hugging Face", "spaCy", "Transformers"],
                "practice_project": "Fine-Tune a DistilBERT Model for Financial News Sentiment Analysis with Explainability",
                "estimated_time": "3 weeks"
            },
            {
                "step": 6,
                "skill": "model deployment & mlops",
                "phase": "Production ML",
                "topics": ["Exporting models (ONNX, joblib, torchscript)", "Building model serving REST APIs with FastAPI", "Containerizing model service with Docker and tracking experiments with MLflow"],
                "required_tools": ["FastAPI", "Docker", "MLflow", "Render / AWS"],
                "practice_project": "Deploy a Real-Time ML Scoring API with Docker, FastAPI, and Automated CI/CD Testing",
                "estimated_time": "3 weeks"
            }
        ],
        "portfolio_projects": [
            "End-to-End Customer Lifetime Value Prediction Pipeline with Automated Feature Store",
            "Multi-Modal Medical Diagnosis App combining Clinical Data and Chest X-Ray Imaging",
            "Real-Time Sentiment and Named-Entity Extraction Engine for Social Media Feeds"
        ],
        "interview_prep": [
            "Explain the bias-variance tradeoff and how regularization (L1/L2) mitigates overfitting.",
            "Describe the mathematical intuition behind Gradient Boosting compared to Random Forest.",
            "How do you evaluate a model when positive class frequency is only 0.1% (severe imbalance)?"
        ],
        "resume_guidance": "Quantify business impact on portfolio projects (e.g. 'reduced churn by 14%', 'improved ROC-AUC from 0.72 to 0.89')."
    },
    "ai_engineer": {
        "career": "AI Engineer",
        "title": "Complete AI & LLM Systems Engineer Roadmap",
        "category": "Artificial Intelligence & Generative AI",
        "estimated_duration": "4-6 months",
        "summary": "Build production-grade Generative AI applications, Retrieval-Augmented Generation (RAG) pipelines, multi-agent workflows, vector databases, and scalable inference systems.",
        "steps": [
            {
                "step": 1,
                "skill": "ai programming foundations",
                "phase": "Foundations",
                "topics": ["Python 3.12+ advanced patterns, typing, async I/O", "PyTorch fundamentals and tensor operations", "API integration with Gemini, Anthropic, and OpenAI endpoints"],
                "required_tools": ["Python", "PyTorch", "Gemini API SDK", "Jupyter"],
                "practice_project": "Build an Automated Code Review Assistant using the Gemini 1.5 Pro API",
                "estimated_time": "3 weeks"
            },
            {
                "step": 2,
                "skill": "prompt engineering & structured outputs",
                "phase": "Prompt Design & Schema",
                "topics": ["Chain-of-thought, few-shot, and tree-of-thought prompting", "Pydantic structured output validation and JSON Schema enforcement", "Guardrails and prompt injection defenses"],
                "required_tools": ["Pydantic", "Instructor", "OpenAI / Gemini SDKs"],
                "practice_project": "Build a Structured Medical Report Extraction Engine with 100% Validated JSON Outputs",
                "estimated_time": "2 weeks"
            },
            {
                "step": 3,
                "skill": "vector embeddings & retrieval augmented generation (rag)",
                "phase": "Information Retrieval",
                "topics": ["Dense vector embeddings (OpenAI, HuggingFace, Cohere)", "Vector databases: Pinecone, Qdrant, ChromaDB, pgvector", "Chunking strategies, hybrid search (BM25 + Dense), and cross-encoder re-ranking"],
                "required_tools": ["pgvector / ChromaDB", "Sentence-Transformers", "LangChain / LlamaIndex"],
                "practice_project": "Build an Enterprise Knowledge Base QA System over 500+ PDF Documents with Source Citations",
                "estimated_time": "4 weeks"
            },
            {
                "step": 4,
                "skill": "agentic ai & tool integration",
                "phase": "Autonomous Agents",
                "topics": ["ReAct agent pattern and function calling / tool execution", "Multi-agent collaboration architectures (LangGraph, CrewAI)", "State management, human-in-the-loop validation, and memory persistence"],
                "required_tools": ["LangGraph", "CrewAI", "PostgreSQL"],
                "practice_project": "Build an Autonomous Market Research Agent that Queries Web APIs, Synthesizes Data, and Generates PDF Briefs",
                "estimated_time": "4 weeks"
            },
            {
                "step": 5,
                "skill": "fine-tuning & open-source models",
                "phase": "Model Customization",
                "topics": ["Open-source LLMs: Llama 3, Mistral, Gemma", "LoRA and QLoRA parameter-efficient fine-tuning", "Dataset creation, synthetic data generation, and evaluation with Ragas"],
                "required_tools": ["Hugging Face PEFT", "Unsloth", "RunPod / Colab Pro"],
                "practice_project": "Fine-Tune a Llama-3-8B Model on Specialized Legal/Domain Data using QLoRA",
                "estimated_time": "3 weeks"
            },
            {
                "step": 6,
                "skill": "production ai ops & scalability",
                "phase": "Deployment & Monitoring",
                "topics": ["High-throughput LLM serving with vLLM / Ollama", "Caching with Redis / GPTCache to cut API costs by 60%", "Observability with Langfuse / Arize Phoenix, latency tracking, and evaluation harness"],
                "required_tools": ["vLLM", "Docker", "Langfuse", "FastAPI"],
                "practice_project": "Deploy a Production RAG Chatbot Service with Streaming Responses, Latency Tracking, and Langfuse Tracing",
                "estimated_time": "3 weeks"
            }
        ],
        "portfolio_projects": [
            "Production RAG Pipeline with Hybrid Search, Re-ranking, and Grounded Source Citations",
            "Multi-Agent Software Development Team that Generates, Tests, and Fixes Buggy Code",
            "Self-Hosted Domain-Specific Fine-Tuned LLM Service with vLLM and Docker"
        ],
        "interview_prep": [
            "Explain how Vector Similarity Search works (Cosine vs Dot Product vs Euclidean) and HNSW indexing.",
            "Compare RAG vs Model Fine-Tuning: when should an organization choose which?",
            "How do you prevent hallucinations and enforce strict adherence to ground truth context?"
        ],
        "resume_guidance": "Demonstrate real RAG/Agent applications deployed to production with vector databases, cost optimizations, and hallucination reduction metrics."
    },
    "ui_ux_designer": {
        "career": "UI/UX Designer",
        "title": "Complete UI/UX & Product Design Roadmap",
        "category": "Design & User Experience",
        "estimated_duration": "4-6 months",
        "summary": "Master user research, information architecture, wireframing, high-fidelity UI design in Figma, design systems, interactive prototyping, and usability testing.",
        "steps": [
            {
                "step": 1,
                "skill": "ux foundations & design thinking",
                "phase": "Research & Strategy",
                "topics": ["The 5 stages of Design Thinking (Empathize, Define, Ideate, Prototype, Test)", "User interviews, surveys, and qualitative synthesis", "User personas, empathy maps, and journey mapping"],
                "required_tools": ["FigJam / Miro", "Notion", "Google Forms"],
                "practice_project": "Conduct 5 User Interviews and Create Comprehensive Personas and Journey Maps for a Mental Health App",
                "estimated_time": "3 weeks"
            },
            {
                "step": 2,
                "skill": "information architecture & wireframing",
                "phase": "Structure & Flow",
                "topics": ["Site maps, user flows, and task analysis", "Card sorting and tree testing for navigation design", "Low-fidelity wireframing and rapid concept sketching"],
                "required_tools": ["Figma", "Whimsical / Balsamiq"],
                "practice_project": "Design Complete User Flows and 15 Low-Fidelity Wireframes for a Freelance Job Marketplace",
                "estimated_time": "3 weeks"
            },
            {
                "step": 3,
                "skill": "visual design & figma mastery",
                "phase": "UI Execution",
                "topics": ["Typography scales, color harmony, and accessibility (WCAG AA/AAA)", "Figma Auto-Layout 5.0, constraints, and grid systems", "Iconography, imagery, spacing, and micro-copy"],
                "required_tools": ["Figma", "Contrast Checker Plugin", "Google Fonts"],
                "practice_project": "Design 10 High-Fidelity Mobile App Screens with Pixel-Perfect Auto-Layout in Figma",
                "estimated_time": "3 weeks"
            },
            {
                "step": 4,
                "skill": "design systems & component libraries",
                "phase": "Scalable Systems",
                "topics": ["Atomic Design methodology (Atoms, Molecules, Organisms)", "Figma Components, Variants, Component Properties, and Design Tokens", "Creating consistent, themeable dark/light mode UI kits"],
                "required_tools": ["Figma Design Systems", "Tokens Studio plugin"],
                "practice_project": "Build a Complete 40+ Component Production Design System with Buttons, Inputs, Cards, and Modals",
                "estimated_time": "4 weeks"
            },
            {
                "step": 5,
                "skill": "interactive prototyping & micro-interactions",
                "phase": "Prototyping & Motion",
                "topics": ["Figma Smart Animate, interactive components, and transitions", "Mobile gesture interactions (swipes, pull-to-refresh, bottom sheets)", "Handoff to developers with redlines, specs, and asset exports"],
                "required_tools": ["Figma Prototyping", "Zeplin / Figma Dev Mode"],
                "practice_project": "Build a Fully Clickable, High-Fidelity Mobile App Prototype with Animated Micro-Interactions",
                "estimated_time": "3 weeks"
            },
            {
                "step": 6,
                "skill": "usability testing & portfolio case studies",
                "phase": "Validation & Career",
                "topics": ["Moderated and unmoderated usability testing with Maze", "Synthesizing test findings into actionable UI iterations", "Writing in-depth UX case studies documenting problem, process, iterations, and metrics"],
                "required_tools": ["Maze", "Loom", "Webflow / Notion / Framer"],
                "practice_project": "Conduct Usability Tests on Your Prototype, Iterate Design Based on Feedback, and Publish Complete Case Study",
                "estimated_time": "3 weeks"
            }
        ],
        "portfolio_projects": [
            "Complete Mobile Banking App Case Study: From Problem Definition to Tested High-Fidelity Prototype",
            "B2B SaaS Analytics Platform Redesign with Comprehensive Design System in Figma",
            "E-Commerce Checkout Flow Redesign with A/B Usability Testing and Conversion Optimization"
        ],
        "interview_prep": [
            "Walk me through your design process from initial brief to final handoff.",
            "Tell me about a design decision you made that was challenged by engineering or business stakeholders and how you handled it.",
            "How do you design for accessibility and ensure compliance with WCAG standards?"
        ],
        "resume_guidance": "Include a live portfolio link (Framer/Notion/Webflow) with 2-3 in-depth case studies showing process, iterations, and business outcomes."
    },
    "devops_engineer": {
        "career": "DevOps Engineer",
        "title": "Complete DevOps & Cloud Infrastructure Roadmap",
        "category": "Cloud & Infrastructure",
        "estimated_duration": "5-7 months",
        "summary": "Master Linux systems, containerization with Docker, Kubernetes orchestration, CI/CD pipelines, Infrastructure as Code with Terraform, cloud platforms, and production observability.",
        "steps": [
            {
                "step": 1,
                "skill": "linux administration & shell scripting",
                "phase": "Foundations",
                "topics": ["Linux file hierarchy, permissions, process management (systemd)", "Bash scripting, automation, sed, awk, cron jobs", "Networking CLI: netstat, ss, curl, dig, iptables, SSH key management"],
                "required_tools": ["Ubuntu Server / Debian", "Bash", "SSH"],
                "practice_project": "Write an Automated Server Hardening and Backup Bash Script with Scheduled Execution and Telegram Alerts",
                "estimated_time": "3 weeks"
            },
            {
                "step": 2,
                "skill": "git & collaborative version control",
                "phase": "Source Control & Branching",
                "topics": ["Advanced Git: interactive rebase, cherry-pick, bisect", "Git branching strategies: GitFlow, Trunk-Based Development", "Pre-commit hooks, linting automation, and branch protection rules"],
                "required_tools": ["Git", "GitHub / GitLab", "pre-commit"],
                "practice_project": "Configure a Repository with Branch Rules, Semantic Release Tagging, and Pre-Commit Linters",
                "estimated_time": "2 weeks"
            },
            {
                "step": 3,
                "skill": "containerization with docker",
                "phase": "Containers",
                "topics": ["Docker architecture, namespaces, and cgroups", "Writing secure, lightweight multi-stage Dockerfiles", "Docker Compose for local multi-service orchestration (Web + DB + Redis)"],
                "required_tools": ["Docker", "Docker Compose", "Docker Hub / GitHub Container Registry"],
                "practice_project": "Containerize a Full-Stack Python/Node Application with Multi-Stage Builds reducing image size from 1.2GB to 85MB",
                "estimated_time": "3 weeks"
            },
            {
                "step": 4,
                "skill": "continuous integration & delivery (ci/cd)",
                "phase": "Automation Pipelines",
                "topics": ["GitHub Actions & GitLab CI workflows", "Automated testing, linting, and vulnerability scanning (Trivy, SonarQube)", "Automated container builds, registry push, and CD deployment to staging/production"],
                "required_tools": ["GitHub Actions", "Trivy", "Docker Hub"],
                "practice_project": "Build an End-to-End CI/CD Pipeline on GitHub Actions with Automated Testing, Security Scans, and Zero-Downtime Deployment",
                "estimated_time": "3 weeks"
            },
            {
                "step": 5,
                "skill": "kubernetes & container orchestration",
                "phase": "Orchestration",
                "topics": ["Kubernetes core concepts: Pods, Deployments, Services, ConfigMaps, Secrets", "Ingress controllers, TLS termination, and horizontal pod autoscaling (HPA)", "Packaging applications with Helm charts"],
                "required_tools": ["Minikube / k3s / Kind", "kubectl", "Helm"],
                "practice_project": "Deploy and Autoscale a Multi-Tier Application on Kubernetes with Helm Charts and Ingress SSL",
                "estimated_time": "5 weeks"
            },
            {
                "step": 6,
                "skill": "infrastructure as code (iac) & observability",
                "phase": "Cloud & Reliability",
                "topics": ["Terraform syntax, modules, state management on AWS / GCP", "Cloud resources: VPCs, subnets, IAM, security groups, RDS", "Observability stack: Prometheus, Grafana, Loki / ELK, alerting rules"],
                "required_tools": ["Terraform", "AWS / GCP Free Tier", "Prometheus", "Grafana"],
                "practice_project": "Provision an Entire Scalable AWS Infrastructure via Terraform with Automated Prometheus/Grafana Monitoring",
                "estimated_time": "4 weeks"
            }
        ],
        "portfolio_projects": [
            "Complete GitOps Kubernetes Deployment Pipeline with ArgoCD and Helm",
            "Multi-Environment Infrastructure Provisioning with Terraform on AWS (Dev, Staging, Prod)",
            "Production Observability Stack with Distributed Tracing, Alerting, and Self-Healing Pods"
        ],
        "interview_prep": [
            "Explain the difference between a Process, a Container, and a Virtual Machine.",
            "How does Kubernetes Service discovery and networking work across nodes?",
            "What is Infrastructure as Code drift and how does Terraform detect and resolve it?"
        ],
        "resume_guidance": "Highlight tools (Docker, Kubernetes, Terraform, AWS, GitHub Actions) and quantify improvements (e.g. 'reduced deployment cycle from 3 days to 12 minutes')."
    },
    "mobile_developer": {
        "career": "Mobile App Developer",
        "title": "Complete Mobile App Developer Roadmap (Flutter & React Native)",
        "category": "Mobile Engineering",
        "estimated_duration": "4-6 months",
        "summary": "Master cross-platform mobile development with Flutter or React Native, state management, device hardware APIs, offline persistence, and App Store publishing.",
        "steps": [
            {
                "step": 1,
                "skill": "mobile development foundations",
                "phase": "Language & Setup",
                "topics": ["Dart fundamentals (for Flutter) or Modern TypeScript (for React Native)", "Mobile app architecture, lifecycle, and emulators", "Layout systems: Widgets/Flexbox, responsive screens for iOS & Android"],
                "required_tools": ["Flutter SDK / React Native CLI", "VS Code / Android Studio", "Android Emulator & iOS Simulator"],
                "practice_project": "Build a Responsive Habit Tracking Mobile App with Clean UI and Custom Theme Support",
                "estimated_time": "3 weeks"
            },
            {
                "step": 2,
                "skill": "state management & navigation",
                "phase": "Architecture",
                "topics": ["State management patterns (Riverpod / Bloc in Flutter; Redux Toolkit / Zustand in React Native)", "Declarative routing, deep linking, and tab/drawer navigation", "Clean Architecture and separation of concerns"],
                "required_tools": ["Riverpod / Redux", "GoRouter / React Navigation"],
                "practice_project": "Build a Multi-Screen Recipe Discovery App with Dynamic Filtering, Search, and Favorites State",
                "estimated_time": "3 weeks"
            },
            {
                "step": 3,
                "skill": "networking, rest apis & caching",
                "phase": "Data & Connectivity",
                "topics": ["HTTP networking with Dio / Axios", "JSON serialization, error handling, and retry policies", "Offline-first caching with SQLite / Hive / WatermelonDB"],
                "required_tools": ["Dio / Axios", "SQLite / Hive", "Postman"],
                "practice_project": "Build an Offline-First Weather & News App with Automatic Background Sync and Local SQLite Storage",
                "estimated_time": "3 weeks"
            },
            {
                "step": 4,
                "skill": "device hardware & native integrations",
                "phase": "Native Capabilities",
                "topics": ["Camera, photo gallery, and file upload", "Geolocation, GPS tracking, and Google Maps integration", "Push notifications with Firebase Cloud Messaging (FCM)"],
                "required_tools": ["Firebase", "Google Maps SDK", "Device Permissions API"],
                "practice_project": "Build a Fitness Step & Route Tracker with Live Map Drawing and Push Notification Reminders",
                "estimated_time": "3 weeks"
            },
            {
                "step": 5,
                "skill": "authentication, security & payments",
                "phase": "Security & Monetization",
                "topics": ["Biometric authentication (FaceID, Fingerprint)", "Secure token storage (Keychain, EncryptedSharedPreferences)", "In-app purchases and Stripe payment integration"],
                "required_tools": ["Stripe SDK", "Local Auth Plugin", "Secure Storage"],
                "practice_project": "Build an E-Commerce Mobile App with Biometric Checkout and Stripe Payment Processing",
                "estimated_time": "3 weeks"
            },
            {
                "step": 6,
                "skill": "testing, cicd & app store publishing",
                "phase": "Release Engineering",
                "topics": ["Unit, widget, and integration testing", "Automating builds with Fastlane and GitHub Actions", "Google Play Store and Apple App Store signing, review guidelines, and release management"],
                "required_tools": ["Fastlane", "Google Play Console", "Apple Developer Account"],
                "practice_project": "Set Up Automated Fastlane Release Pipeline to Build Signed Android APK/AAB and iOS IPA Binaries",
                "estimated_time": "3 weeks"
            }
        ],
        "portfolio_projects": [
            "Production-Ready Fitness & Nutrition Tracker with Offline Sync and Apple Health / Google Fit Integration",
            "Real-Time Social Marketplace App with In-App Messaging, Push Notifications, and Payment Processing",
            "Personal Finance Tracker with Biometric Login, Interactive Charts, and PDF Statement Exports"
        ],
        "interview_prep": [
            "Compare Flutter vs React Native vs Native (Swift/Kotlin): pros, cons, and performance tradeoffs.",
            "How do you ensure smooth 60fps animations and prevent UI thread jank in mobile apps?",
            "Explain how mobile background tasks and push notification payloads are handled when the app is terminated."
        ],
        "resume_guidance": "Include links to published apps on Google Play Store / Apple TestFlight, GitHub repository links, and video demos."
    }
}
