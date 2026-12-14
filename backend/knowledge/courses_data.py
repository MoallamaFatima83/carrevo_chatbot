"""
Carrevo Courses & Skills Knowledge Base.
Structured educational data covering 12 major domains with beginner, intermediate,
and advanced topics, code examples, tutorials, exercises, projects, and interview questions.
"""

COURSES_DATA = {
    # ---------------------------------------------------------------------------
    # A. PROGRAMMING LANGUAGES
    # ---------------------------------------------------------------------------
    "python": {
        "id": "python",
        "name": "Python Programming",
        "category": "Programming Languages",
        "intro": "Python is a versatile, high-level programming language known for readable syntax and vast ecosystem across web, data, and AI.",
        "definition": "An interpreted, dynamically typed, multi-paradigm language emphasizing developer productivity and code readability.",
        "prerequisites": ["Basic computer literacy", "Logical thinking"],
        "learning_time": "8-12 weeks for solid proficiency",
        "related_skills": ["django", "flask", "data science", "machine learning", "automation"],
        "beginner": {
            "topics": ["Variables & Data Types", "Conditionals (if/elif/else)", "Loops (for/while)", "Functions & Scope", "Lists, Tuples, Dictionaries, Sets", "File I/O"],
            "syntax_guide": "def function_name(param):\n    return result",
            "code_example": (
                "# Calculate student grades\n"
                "def calculate_grade(score):\n"
                "    if score >= 90:\n"
                "        return 'A'\n"
                "    elif score >= 75:\n"
                "        return 'B'\n"
                "    elif score >= 60:\n"
                "        return 'C'\n"
                "    else:\n"
                "        return 'F'\n\n"
                "scores = [95, 82, 67, 45]\n"
                "for s in scores:\n"
                "    print(f'Score {s}: Grade {calculate_grade(s)}')\n"
            ),
            "expected_output": "Score 95: Grade A\nScore 82: Grade B\nScore 67: Grade C\nScore 45: Grade F",
            "exercises": [
                "Write a function to check if a word is a palindrome.",
                "Build a number guessing game with random module.",
                "Count word frequencies in a text file."
            ]
        },
        "intermediate": {
            "topics": ["Object-Oriented Programming (Classes, Inheritance, Polymorphism)", "Exception Handling (try/except/finally)", "List Comprehensions & Generators", "Decorators & Context Managers", "Modules & Virtual Environments (venv, pip)", "Working with APIs (requests)"],
            "assignments": [
                "Create a Library Management System using classes with Book, Member, and Loan.",
                "Fetch live weather data from an API and parse JSON output into formatted summary.",
                "Build a CLI contact book saving entries to CSV/JSON."
            ],
            "mini_projects": ["CLI Expense Tracker", "Web Scraper using BeautifulSoup", "Automated Excel Report Generator"]
        },
        "advanced": {
            "topics": ["Multithreading & Multiprocessing", "AsyncIO (async/await concurrency)", "Metaprogramming & Descriptors", "Unit Testing with pytest & Mocking", "Performance Profiling & C-Extensions", "Packaging & PyPI Distribution"],
            "major_projects": [
                "Full-stack REST API with Flask/FastAPI, SQLAlchemy, and JWT authentication.",
                "Real-time Chat Server using AsyncIO WebSockets.",
                "Automated Data Pipeline extracting, cleaning, and storing external metrics."
            ]
        },
        "interview_questions": [
            {"q": "What is the difference between list and tuple in Python?", "a": "Lists are mutable (can be changed after creation) while tuples are immutable. Tuples are faster and can be used as dictionary keys."},
            {"q": "How does Python memory management work?", "a": "Python uses a private heap containing all objects and data structures. It manages memory using reference counting combined with a cyclic garbage collector."},
            {"q": "Explain decorators and write a simple execution-time decorator.", "a": "Decorators wrap a function to extend its behavior without modifying it directly, using the @decorator syntax."}
        ],
        "learning_resources": ["Python Official Docs (python.org)", "Automate the Boring Stuff with Python", "Fluent Python by Luciano Ramalho", "Corey Schafer YouTube tutorials"],
        "next_steps": ["Choose a specialization: Web (Flask/Django), Data Science (Pandas/NumPy), or Automation/DevOps."]
    },

    "java": {
        "id": "java",
        "name": "Java Programming",
        "category": "Programming Languages",
        "intro": "Java is an object-oriented, write-once-run-anywhere language used extensively in enterprise backends, Android, and distributed systems.",
        "definition": "A compiled, class-based, object-oriented language executed on the Java Virtual Machine (JVM).",
        "prerequisites": ["Basic computer knowledge", "Basic math & logic"],
        "learning_time": "10-14 weeks",
        "related_skills": ["spring boot", "android", "microservices", "sql", "hibernate"],
        "beginner": {
            "topics": ["JVM, JRE, JDK architecture", "Data types and operators", "Control statements", "Arrays & Strings", "Basic OOP (Classes & Objects)"],
            "syntax_guide": "public class Main {\n    public static void main(String[] args) {\n        System.out.println(\"Hello, World!\");\n    }\n}",
            "code_example": (
                "public class BankAccount {\n"
                "    private double balance;\n"
                "    public BankAccount(double initial) { this.balance = initial; }\n"
                "    public void deposit(double amt) { balance += amt; }\n"
                "    public double getBalance() { return balance; }\n"
                "    public static void main(String[] args) {\n"
                "        BankAccount acc = new BankAccount(500.0);\n"
                "        acc.deposit(250.0);\n"
                "        System.out.println(\"Balance: $\" + acc.getBalance());\n"
                "    }\n"
                "}"
            ),
            "expected_output": "Balance: $750.0",
            "exercises": [
                "Write a program to reverse an array without using in-built reverse methods.",
                "Build a simple calculator taking user input via Scanner.",
                "Check whether an integer is prime."
            ]
        },
        "intermediate": {
            "topics": ["Inheritance, Interfaces, & Abstract Classes", "Java Collections Framework (ArrayList, HashMap, HashSet)", "Generics", "Exception Handling", "Streams API & Lambda Expressions (Java 8+)", "File I/O & Serialization"],
            "assignments": ["Build a Student Gradebook application using ArrayList and HashMaps.", "Implement an inventory management system with custom exceptions."],
            "mini_projects": ["Console Banking Application", "Multi-threaded Ticket Booking Simulator"]
        },
        "advanced": {
            "topics": ["Spring Boot & Spring Framework", "Hibernate & JPA ORM", "Concurrency & Thread Pools (java.util.concurrent)", "Design Patterns (Singleton, Factory, Observer)", "Microservices Architecture & RESTful APIs", "JVM Tuning & Garbage Collection Optimization"],
            "major_projects": [
                "E-Commerce Backend REST API with Spring Boot, Spring Data JPA, and PostgreSQL.",
                "Hospital Management Microservices system with Eureka discovery and API Gateway."
            ]
        },
        "interview_questions": [
            {"q": "What is the difference between JDK, JRE, and JVM?", "a": "JVM executes bytecode. JRE provides libraries + JVM to run Java apps. JDK is the full development kit containing compiler (javac), debugger, and JRE."},
            {"q": "What is the difference between HashMap and ConcurrentHashMap?", "a": "HashMap is not thread-safe. ConcurrentHashMap segments the map to allow thread-safe concurrent reads and selective locking on writes."}
        ],
        "learning_resources": ["Oracle Java Documentation", "Java: The Complete Reference", "Head First Java", "Baeldung Java Tutorials"],
        "next_steps": ["Learn Spring Boot for enterprise backend development or Kotlin for modern Android development."]
    },

    "javascript": {
        "id": "javascript",
        "name": "JavaScript (ES6+)",
        "category": "Programming Languages",
        "intro": "JavaScript is the programming language of the Web, powering dynamic frontends, responsive UIs, and scalable backend servers with Node.js.",
        "definition": "A lightweight, interpreted, just-in-time compiled, multi-paradigm language with first-class functions and prototype-based OOP.",
        "prerequisites": ["HTML & CSS basics"],
        "learning_time": "8-10 weeks",
        "related_skills": ["typescript", "react", "node.js", "html", "css"],
        "beginner": {
            "topics": ["Variables (let, const, var)", "Data types & Type coercion", "Functions & Arrow Functions", "DOM Manipulation", "Event Listeners", "Arrays & Array Methods (map, filter, reduce)"],
            "syntax_guide": "const add = (a, b) => a + b;",
            "code_example": (
                "const users = [\n"
                "  { name: 'Aarav', role: 'admin', active: true },\n"
                "  { name: 'Priya', role: 'developer', active: false },\n"
                "  { name: 'Rohan', role: 'developer', active: true }\n"
                "];\n"
                "const activeDevs = users\n"
                "  .filter(u => u.active && u.role === 'developer')\n"
                "  .map(u => u.name);\n"
                "console.log('Active Developers:', activeDevs.join(', '));"
            ),
            "expected_output": "Active Developers: Rohan",
            "exercises": [
                "Build an interactive countdown timer.",
                "Create a dynamic todo list with add, mark complete, and delete actions.",
                "Validate an email and password form in real-time."
            ]
        },
        "intermediate": {
            "topics": ["Asynchronous JavaScript (Callbacks, Promises, async/await)", "Fetch API & AJAX", "Closures & Scope Chain", "The Event Loop & Execution Context", "ES6+ Modules (import/export)", "Local Storage & Session Storage"],
            "assignments": ["Build a Weather Dashboard fetching data from OpenWeather API.", "Create an interactive Quiz app storing high scores in localStorage."],
            "mini_projects": ["Kanban Task Board", "Currency Converter with live API rates"]
        },
        "advanced": {
            "topics": ["Prototypal Inheritance & Prototypes", "Memory Management & Garbage Collection", "Design Patterns (Module, Observer, Factory)", "WebSockets for Real-Time Communication", "Performance Optimization & Debounce/Throttle", "TypeScript Integration"],
            "major_projects": [
                "Collaborative Real-time Document Editor using WebSockets.",
                "Single Page Application (SPA) with custom client-side router and state management."
            ]
        },
        "interview_questions": [
            {"q": "Explain Event Bubbling and Event Capturing.", "a": "Bubbling travels from target element up the DOM tree to root. Capturing travels from root down to target. stopPropagation() stops propagation."},
            {"q": "What is a closure in JavaScript?", "a": "A closure gives a function access to its outer lexical environment even after the outer function has finished executing."}
        ],
        "learning_resources": ["MDN Web Docs (developer.mozilla.org)", "JavaScript.info", "You Don't Know JS book series", "Eloquent JavaScript"],
        "next_steps": ["Learn React or Vue for modern frontend or Node.js/Express for backend development."]
    },

    "typescript": {
        "id": "typescript",
        "name": "TypeScript",
        "category": "Programming Languages",
        "intro": "TypeScript is a typed superset of JavaScript that compiles to plain JavaScript, bringing static typing, refactoring safety, and enterprise tooling.",
        "definition": "A strongly typed programming language developed by Microsoft that builds on JavaScript by adding type definitions.",
        "prerequisites": ["Solid JavaScript foundations"],
        "learning_time": "4-6 weeks",
        "related_skills": ["javascript", "react", "angular", "node.js", "next.js"],
        "beginner": {
            "topics": ["Basic Types (number, string, boolean, any, unknown, void)", "Type Inference", "Interfaces vs Type Aliases", "Union and Intersection Types", "Function Signatures"],
            "syntax_guide": "interface User {\n  id: number;\n  name: string;\n  email: string;\n  isActive?: boolean;\n}",
            "code_example": (
                "interface Product {\n"
                "  id: number;\n"
                "  name: string;\n"
                "  price: number;\n"
                "}\n"
                "function calculateTotal(items: Product[], taxRate: number): number {\n"
                "  const subtotal = items.reduce((sum, item) => sum + item.price, 0);\n"
                "  return subtotal * (1 + taxRate);\n"
                "}\n"
                "const cart: Product[] = [\n"
                "  { id: 1, name: 'Mechanical Keyboard', price: 80 },\n"
                "  { id: 2, name: 'Gaming Mouse', price: 40 }\n"
                "];\n"
                "console.log('Total:', calculateTotal(cart, 0.08).toFixed(2));"
            ),
            "expected_output": "Total: 129.60",
            "exercises": ["Define a typed interface for a Blog Post with tags, author, and comments.", "Create a type-safe generic identity and swap function."]
        },
        "intermediate": {
            "topics": ["Generics (Functions, Interfaces, Classes)", "Enums and Tuples", "Type Narrowing & Type Guards", "Utility Types (Partial, Pick, Omit, Record)", "tsconfig.json Configuration"],
            "assignments": ["Build a typed state store similar to Redux.", "Create a typed API client for REST endpoints."],
            "mini_projects": ["Type-Safe Task Manager with React/TypeScript", "CLI Argument Parser with strict validation"]
        },
        "advanced": {
            "topics": ["Conditional Types & infer keyword", "Mapped Types & Template Literal Types", "Declaration Merging & ambient types (.d.ts)", "Strict Compiler Flags", "Decorators & Metadata Reflection"],
            "major_projects": ["Full-stack Type-Safe Web App with Next.js, Prisma, and tRPC.", "Publish an NPM package with full .d.ts type declarations."]
        },
        "interview_questions": [
            {"q": "What is the difference between interface and type in TypeScript?", "a": "Interfaces are open for declaration merging and ideal for object shapes; type aliases can define unions, primitives, tuples, and complex mapped types."},
            {"q": "What does unknown type do compared to any?", "a": "any turns off all type checking; unknown requires type checking or narrowing before you can perform operations on it."}
        ],
        "learning_resources": ["TypeScript Official Handbook (typescriptlang.org)", "Total TypeScript by Matt Pocock", "Programming TypeScript by Boris Cherny"],
        "next_steps": ["Build production web apps with React/Next.js or Angular using strict TypeScript."]
    },

    "cpp": {
        "id": "cpp",
        "name": "C++ Programming",
        "category": "Programming Languages",
        "intro": "C++ is a high-performance, compiled language widely used in systems programming, game development, embedded devices, and competitive programming.",
        "definition": "A general-purpose, statically typed, compiled, multiparadigm language providing low-level memory manipulation alongside high-level abstractions.",
        "prerequisites": ["Basic computer architecture", "Logic and math"],
        "learning_time": "12-16 weeks",
        "related_skills": ["c", "data structures and algorithms", "operating systems", "embedded systems", "game development"],
        "beginner": {
            "topics": ["Variables & Data Types", "Control Structures", "Functions & References", "Pointers & Memory Addresses", "Arrays & Vectors", "Basic Classes"],
            "syntax_guide": "#include <iostream>\nint main() {\n    std::cout << \"Hello, World!\\n\";\n    return 0;\n}",
            "code_example": (
                "#include <iostream>\n"
                "#include <vector>\n"
                "#include <numeric>\n\n"
                "int main() {\n"
                "    std::vector<int> numbers = {10, 20, 30, 40, 50};\n"
                "    int sum = 0;\n"
                "    for (int n : numbers) { sum += n; }\n"
                "    std::cout << \"Sum: \" << sum << \"\\n\";\n"
                "    std::cout << \"Average: \" << (double)sum / numbers.size() << \"\\n\";\n"
                "    return 0;\n"
                "}"
            ),
            "expected_output": "Sum: 150\nAverage: 30",
            "exercises": [
                "Implement a dynamic array resizing without using std::vector.",
                "Swap two integers using pointers and references.",
                "Write binary search algorithm on a sorted array."
            ]
        },
        "intermediate": {
            "topics": ["Standard Template Library (STL: vector, map, set, algorithm)", "Constructors, Destructors, Rule of Three/Five", "Dynamic Memory (new/delete, smart pointers: unique_ptr, shared_ptr)", "Operator Overloading", "Virtual Functions & Runtime Polymorphism"],
            "assignments": ["Build a custom Matrix class with matrix addition and multiplication operator overloading.", "Implement a Bank Account System with inheritance hierarchy."],
            "mini_projects": ["Text-based RPG Game", "Custom Memory Allocator / Pool"]
        },
        "advanced": {
            "topics": ["Move Semantics & rvalue references", "Templates & Metaprogramming (SFINAE, Concepts C++20)", "RAII & Exception Safety", "Multi-threading (std::thread, mutex, condition_variable)", "Cache Locality & SIMD Vectorization"],
            "major_projects": [
                "High-performance 2D Physics or Game Engine using OpenGL/SFML.",
                "In-memory Key-Value Database with Write-Ahead Logging."
            ]
        },
        "interview_questions": [
            {"q": "What is the difference between unique_ptr and shared_ptr?", "a": "unique_ptr owns an object exclusively (no copying, only move). shared_ptr shares ownership via reference counting."},
            {"q": "What is a virtual destructor and why is it needed?", "a": "A virtual destructor ensures that when deleting a derived class object through a base class pointer, the derived class destructor is called, preventing resource leaks."}
        ],
        "learning_resources": ["cppreference.com", "LearnCpp.com", "Effective Modern C++ by Scott Meyers", "The C++ Programming Language by Bjarne Stroustrup"],
        "next_steps": ["Master Data Structures and Algorithms for coding interviews, or dive into Game Engines or Systems Programming."]
    },

    "c": {
        "id": "c",
        "name": "C Programming",
        "category": "Programming Languages",
        "intro": "C is the foundational mother of modern programming languages, providing direct hardware access and unmatched efficiency.",
        "definition": "A procedural, statically typed, compiled general-purpose computer programming language supporting structured programming, lexical variable scope, and recursion.",
        "prerequisites": ["Basic computer fundamentals"],
        "learning_time": "6-8 weeks",
        "related_skills": ["c++", "operating systems", "embedded systems", "computer architecture", "dsa"],
        "beginner": {
            "topics": ["Structure of a C program", "Data types and format specifiers", "Operators and precedence", "If-else and switch statements", "Loops", "1D and 2D Arrays", "Functions"],
            "syntax_guide": "#include <stdio.h>\nint main() {\n    printf(\"Hello, World!\\n\");\n    return 0;\n}",
            "code_example": (
                "#include <stdio.h>\n"
                "int factorial(int n) {\n"
                "    if (n <= 1) return 1;\n"
                "    return n * factorial(n - 1);\n"
                "}\n"
                "int main() {\n"
                "    int val = 5;\n"
                "    printf(\"Factorial of %d is %d\\n\", val, factorial(val));\n"
                "    return 0;\n"
                "}"
            ),
            "expected_output": "Factorial of 5 is 120",
            "exercises": ["Write a program to reverse a string in-place.", "Find largest and smallest elements in an array.", "Check whether a matrix is symmetric."]
        },
        "intermediate": {
            "topics": ["Pointers and Pointer Arithmetic", "Dynamic Memory Allocation (malloc, calloc, realloc, free)", "Structures and Unions", "File Handling (fopen, fread, fwrite, fclose)", "Preprocessor Directives and Header Files"],
            "assignments": ["Build a Student Record system saving binary files.", "Implement singly linked list from scratch with insert, delete, and search."],
            "mini_projects": ["Phonebook Management System", "Command-line File Encryptor/Decryptor"]
        },
        "advanced": {
            "topics": ["Function Pointers and Callback Mechanisms", "Bitwise Operations & Bitfields", "Memory Leaks & Valgrind Debugging", "Writing Linux System Calls (fork, exec, pipe)", "Embedded Microcontroller Programming"],
            "major_projects": ["Build a Simple UNIX Shell with command parsing and piping.", "Build a custom HTTP 1.0 Server using raw sockets."]
        },
        "interview_questions": [
            {"q": "What is a dangling pointer?", "a": "A pointer pointing to a memory location that has been deleted or freed."},
            {"q": "What is the difference between malloc() and calloc()?", "a": "malloc() allocates uninitialized memory; calloc() allocates and zero-initializes the memory."}
        ],
        "learning_resources": ["The C Programming Language (K&R)", "C Programming: A Modern Approach by K. N. King"],
        "next_steps": ["Learn Data Structures in C or transition to C++ and Operating Systems."]
    },

    # ---------------------------------------------------------------------------
    # B. WEB DEVELOPMENT
    # ---------------------------------------------------------------------------
    "html": {
        "id": "html",
        "name": "HTML5 (HyperText Markup Language)",
        "category": "Web Development",
        "intro": "HTML5 is the standard markup language used to structure content on the World Wide Web.",
        "definition": "A semantic markup language defining the structure and meaning of web content.",
        "prerequisites": ["None - perfect starting point for web development"],
        "learning_time": "1-2 weeks",
        "related_skills": ["css", "javascript", "web design", "accessibility"],
        "beginner": {
            "topics": ["Document Structure (!DOCTYPE, html, head, body)", "Headings, Paragraphs, Text Formatting", "Links (a) and Images (img)", "Lists (ul, ol, li)", "Tables (table, tr, th, td)", "Forms and Input Types"],
            "syntax_guide": "<!DOCTYPE html>\n<html lang=\"en\">\n<head><title>Page</title></head>\n<body><h1>Content</h1></body>\n</html>",
            "code_example": (
                "<form action=\"/submit\" method=\"POST\">\n"
                "  <label for=\"username\">Username:</label>\n"
                "  <input type=\"text\" id=\"username\" name=\"username\" required>\n"
                "  <label for=\"email\">Email:</label>\n"
                "  <input type=\"email\" id=\"email\" name=\"email\" required>\n"
                "  <button type=\"submit\">Register</button>\n"
                "</form>"
            ),
            "expected_output": "Rendered form with Username, Email input fields and Register submit button.",
            "exercises": ["Build a personal resume page using semantic HTML.", "Create a product registration form with validation attributes."]
        },
        "intermediate": {
            "topics": ["Semantic Elements (header, nav, main, article, section, aside, footer)", "Audio and Video Tags", "HTML Canvas & SVG", "Web Accessibility (ARIA attributes)", "Meta Tags for SEO & Open Graph"],
            "assignments": ["Build a multi-page blog layout using semantic markup.", "Construct an accessible accessible survey form."],
            "mini_projects": ["Personal Portfolio Webpage", "Documentation Landing Page"]
        },
        "advanced": {
            "topics": ["Microdata & Schema.org markup", "Progressive Web App Web Manifest", "Performance Optimization (Lazy loading images, preconnect)", "Internationalization (dir, lang tags)"],
            "major_projects": ["Production-Ready Semantic Web Portal meeting WCAG 2.1 AA Accessibility standards."]
        },
        "interview_questions": [
            {"q": "What is semantic HTML and why is it important?", "a": "Semantic HTML uses tags that clearly describe their meaning (e.g. <article>, <header>, <nav>). It improves accessibility for screen readers and search engine optimization (SEO)."}
        ],
        "learning_resources": ["MDN HTML Documentation", "W3Schools HTML Tutorials"],
        "next_steps": ["Learn CSS3 to style your HTML pages."]
    },

    "css": {
        "id": "css",
        "name": "CSS3 (Cascading Style Sheets)",
        "category": "Web Development",
        "intro": "CSS is used to style and layout web pages, adding colors, typography, animations, and responsive designs across devices.",
        "definition": "A style sheet language used for describing the presentation of a document written in HTML.",
        "prerequisites": ["HTML basics"],
        "learning_time": "3-4 weeks",
        "related_skills": ["html", "javascript", "tailwind", "responsive design", "ui/ux design"],
        "beginner": {
            "topics": ["Selectors, Specificity, and Cascading", "Colors, Fonts, and Typography", "Box Model (margin, border, padding, content)", "Display properties (block, inline, inline-block)", "Basic positioning (static, relative, absolute, fixed)"],
            "syntax_guide": ".card {\n  background: #ffffff;\n  border-radius: 8px;\n  padding: 16px;\n  box-shadow: 0 4px 6px rgba(0,0,0,0.1);\n}",
            "code_example": (
                ".flex-container {\n"
                "  display: flex;\n"
                "  justify-content: space-between;\n"
                "  align-items: center;\n"
                "  gap: 16px;\n"
                "  padding: 20px;\n"
                "  background-color: #f8fafc;\n"
                "}\n"
                ".badge {\n"
                "  background-color: #6366f1;\n"
                "  color: white;\n"
                "  padding: 4px 12px;\n"
                "  border-radius: 9999px;\n"
                "}"
            ),
            "expected_output": "Clean flexbox navigation or card layout with rounded badge pill.",
            "exercises": ["Build a 3-column pricing card layout.", "Style a modern navigation navbar with dropdown hover effects."]
        },
        "intermediate": {
            "topics": ["CSS Flexbox in depth", "CSS Grid Layout", "Media Queries & Responsive Design", "Transitions & Keyframe Animations", "CSS Custom Properties (Variables)"],
            "assignments": ["Build a fully responsive e-commerce product gallery adapting to mobile, tablet, and desktop.", "Create a dark/light mode toggle purely using CSS variables."],
            "mini_projects": ["Responsive Restaurant Menu", "Animated Dashboard UI Cards"]
        },
        "advanced": {
            "topics": ["CSS Architecture (BEM, CSS Modules, Tailwind CSS)", "Modern Layouts (subgrid, container queries)", "CSS Preprocessors (Sass/SCSS)", "Performance Optimization (critical CSS, will-change, content-visibility)"],
            "major_projects": ["Complete Responsive SaaS Landing Page with modern glassmorphism, animations, and dark mode."]
        },
        "interview_questions": [
            {"q": "Explain the CSS Box Model.", "a": "Content -> Padding -> Border -> Margin. box-sizing: border-box ensures width and height include padding and border."},
            {"q": "What is the difference between Flexbox and CSS Grid?", "a": "Flexbox is one-dimensional (row OR column), ideal for components and alignment. CSS Grid is two-dimensional (rows AND columns simultaneously), ideal for full-page layout structures."}
        ],
        "learning_resources": ["CSS-Tricks", "MDN CSS Guide", "Flexbox Froggy & Grid Garden interactive games"],
        "next_steps": ["Learn JavaScript to add dynamic interactivity to styled pages."]
    },

    "react": {
        "id": "react",
        "name": "React.js",
        "category": "Web Development",
        "intro": "React is the industry-standard JavaScript library developed by Meta for building dynamic, component-based user interfaces.",
        "definition": "A declarative, efficient, and flexible JavaScript library for building single-page applications using components and a virtual DOM.",
        "prerequisites": ["HTML", "CSS", "Modern JavaScript (ES6+)"],
        "learning_time": "6-8 weeks",
        "related_skills": ["javascript", "typescript", "next.js", "redux", "tailwind"],
        "beginner": {
            "topics": ["JSX Syntax", "Functional Components", "Props and Prop Types", "State with useState", "Handling Events", "Conditional Rendering and Lists"],
            "syntax_guide": "function Counter() {\n  const [count, setCount] = useState(0);\n  return <button onClick={() => setCount(count + 1)}>Count: {count}</button>;\n}",
            "code_example": (
                "import React, { useState } from 'react';\n\n"
                "export function TodoList() {\n"
                "  const [todos, setTodos] = useState(['Learn React', 'Build App']);\n"
                "  const [input, setInput] = useState('');\n\n"
                "  const addTodo = (e) => {\n"
                "    e.preventDefault();\n"
                "    if (!input.trim()) return;\n"
                "    setTodos([...todos, input.trim()]);\n"
                "    setInput('');\n"
                "  };\n\n"
                "  return (\n"
                "    <div>\n"
                "      <h2>My Tasks</h2>\n"
                "      <form onSubmit={addTodo}>\n"
                "        <input value={input} onChange={(e) => setInput(e.target.value)} placeholder='New task...' />\n"
                "        <button type='submit'>Add</button>\n"
                "      </form>\n"
                "      <ul>{todos.map((t, idx) => <li key={idx}>{t}</li>)}</ul>\n"
                "    </div>\n"
                "  );\n"
                "}"
            ),
            "expected_output": "Interactive task list component where user types task, clicks Add, and list updates reactively.",
            "exercises": ["Build a toggleable dark mode component.", "Create an image carousel with next and previous controls."]
        },
        "intermediate": {
            "topics": ["useEffect and Component Lifecycle", "Custom Hooks", "useContext for Global State", "useReducer and useMemo/useCallback", "React Router for Multi-Page SPAs", "Form Handling with React Hook Form"],
            "assignments": ["Build a Recipe Finder app using an external API with search, filters, and detail pages.", "Build a shopping cart with persistent state."],
            "mini_projects": ["Crypto Price Tracker", "Kanban Board using React Drag and Drop"]
        },
        "advanced": {
            "topics": ["Next.js (App Router, Server Components, SSR, SSG)", "State Management (Redux Toolkit, Zustand)", "Performance Optimization (React.memo, code-splitting with React.lazy)", "Server Actions & API Routes", "Testing with React Testing Library & Vitest"],
            "major_projects": [
                "Full-Stack E-Commerce Store with Next.js, Stripe Payments, and PostgreSQL.",
                "Real-time Collaboration Dashboard with Supabase and React."
            ]
        },
        "interview_questions": [
            {"q": "What is the Virtual DOM and how does React reconciliation work?", "a": "The Virtual DOM is a lightweight JavaScript representation of the real DOM. When state changes, React diffs the new Virtual DOM with the previous snapshot (reconciliation) and updates only the changed nodes in the real DOM."},
            {"q": "Explain rules of React Hooks.", "a": "1. Call hooks only at the top level of a component (never inside loops, conditions, or nested functions). 2. Call hooks only from React functional components or custom hooks."}
        ],
        "learning_resources": ["react.dev (Official documentation)", "Kent C. Dodds Blog", "Epic React", "FullStackOpen by University of Helsinki"],
        "next_steps": ["Learn Next.js for production full-stack web applications."]
    },

    "nodejs": {
        "id": "nodejs",
        "name": "Node.js & Express.js",
        "category": "Web Development",
        "intro": "Node.js lets developers write scalable server-side applications in JavaScript, powered by Google Chrome's V8 engine.",
        "definition": "An open-source, cross-platform JavaScript runtime environment executing code outside a web browser, utilizing an asynchronous, event-driven I/O model.",
        "prerequisites": ["JavaScript (ES6+)", "HTTP basics"],
        "learning_time": "6-8 weeks",
        "related_skills": ["javascript", "express", "mongodb", "postgresql", "rest apis"],
        "beginner": {
            "topics": ["Node.js Architecture & Event Loop", "Core Modules (fs, path, http, os)", "NPM (package.json, dependencies, scripts)", "Building a basic HTTP Server", "Express.js Basics (Routing, Request, Response)"],
            "syntax_guide": "const express = require('express');\nconst app = express();\napp.listen(3000, () => console.log('Server running on 3000'));",
            "code_example": (
                "const express = require('express');\n"
                "const app = express();\n"
                "app.use(express.json());\n\n"
                "let items = [{ id: 1, name: 'Laptop' }, { id: 2, name: 'Phone' }];\n\n"
                "app.get('/api/items', (req, res) => res.json(items));\n"
                "app.post('/api/items', (req, res) => {\n"
                "  const newItem = { id: items.length + 1, name: req.body.name };\n"
                "  items.push(newItem);\n"
                "  res.status(201).json(newItem);\n"
                "});\n\n"
                "app.listen(3000, () => console.log('API listening on http://localhost:3000'));"
            ),
            "expected_output": "REST API listening on port 3000 supporting GET and POST requests.",
            "exercises": ["Build a file logger middleware that writes every request method and URL to a text file.", "Create CRUD endpoints for a notes manager."]
        },
        "intermediate": {
            "topics": ["Express Middleware & Error Handling", "RESTful API Design Standards", "Connecting Databases (PostgreSQL / MongoDB / Prisma)", "Authentication with JWT & bcrypt", "Input Validation (Zod / Joi)", "Environment Variables with dotenv"],
            "assignments": ["Build a Secure User Authentication API with registration, login, and password hashing.", "Build a Bookstore API with pagination and filtering."],
            "mini_projects": ["URL Shortener Service with Redis caching", "Job Board Backend with PostgreSQL"]
        },
        "advanced": {
            "topics": ["WebSockets with Socket.io", "Microservices & Message Queues (RabbitMQ/Kafka)", "Rate Limiting & Security (Helmet, CORS)", "Docker Containerization", "Clustering & PM2 Process Management"],
            "major_projects": ["Enterprise Multi-tenant SaaS Backend with Role-Based Access Control (RBAC) and Stripe billing."]
        },
        "interview_questions": [
            {"q": "Explain the Node.js Event Loop.", "a": "The event loop enables non-blocking I/O operations by offloading tasks to the system kernel whenever possible. It executes through phases: Timers -> Pending Callbacks -> Idle/Prepare -> Poll -> Check (setImmediate) -> Close Callbacks."},
            {"q": "What is the difference between synchronous and asynchronous code in Node.js?", "a": "Synchronous functions block the single thread until completion. Asynchronous functions register callbacks or return promises, allowing the thread to serve other requests concurrently."}
        ],
        "learning_resources": ["Nodejs.org official docs", "Expressjs.com guide", "Node.js Design Patterns by Mario Casciaro"],
        "next_steps": ["Learn relational database design (PostgreSQL) or cloud deployment (AWS/Docker)."]
    },

    # ---------------------------------------------------------------------------
    # D. DATABASES
    # ---------------------------------------------------------------------------
    "sql": {
        "id": "sql",
        "name": "SQL & Relational Databases (PostgreSQL / MySQL)",
        "category": "Databases",
        "intro": "SQL (Structured Query Language) is the universally required language for managing, querying, and modeling relational databases.",
        "definition": "A domain-specific language used in programming and designed for managing data held in a relational database management system (RDBMS).",
        "prerequisites": ["Basic computer knowledge"],
        "learning_time": "4-6 weeks",
        "related_skills": ["postgresql", "mysql", "python", "data analytics", "backend development"],
        "beginner": {
            "topics": ["Relational Concepts (Tables, Rows, Columns, Primary Keys)", "SELECT, WHERE, ORDER BY, LIMIT", "INSERT, UPDATE, DELETE", "Aggregate Functions (COUNT, SUM, AVG, MIN, MAX)", "GROUP BY and HAVING", "Basic JOINS (INNER, LEFT)"],
            "syntax_guide": "SELECT column1, COUNT(*) FROM table_name WHERE condition GROUP BY column1 HAVING count > 1 ORDER BY column1 ASC;",
            "code_example": (
                "-- Find top 3 departments by average employee salary\n"
                "SELECT \n"
                "    department_name,\n"
                "    COUNT(e.id) AS total_employees,\n"
                "    ROUND(AVG(salary), 2) AS avg_salary\n"
                "FROM employees e\n"
                "JOIN departments d ON e.dept_id = d.id\n"
                "WHERE e.status = 'active'\n"
                "GROUP BY department_name\n"
                "HAVING COUNT(e.id) >= 5\n"
                "ORDER BY avg_salary DESC\n"
                "LIMIT 3;"
            ),
            "expected_output": "department_name | total_employees | avg_salary\nEngineering     | 18              | 94500.00\nProduct         | 7               | 89200.00\nData Science    | 6               | 87000.00",
            "exercises": [
                "Write a query to find the second highest salary without using LIMIT.",
                "Find all customers who made orders totaling more than $500 in the last 30 days.",
                "Write an UPDATE query to apply a 10% bonus to sales team members."
            ]
        },
        "intermediate": {
            "topics": ["Complex JOINS (RIGHT, FULL OUTER, CROSS, SELF JOIN)", "Subqueries and Correlated Subqueries", "Common Table Expressions (WITH / CTEs)", "Window Functions (ROW_NUMBER, RANK, DENSE_RANK, LAG, LEAD)", "Database Normalization (1NF, 2NF, 3NF, BCNF)", "Foreign Keys and Cascading Constraints"],
            "assignments": ["Design a normalized schema for an online University Course Registration system.", "Write a query calculating cumulative month-over-month revenue growth using window functions."],
            "mini_projects": ["E-Commerce Database Schema Design", "Inventory & Warehouse Analytics Database"]
        },
        "advanced": {
            "topics": ["Indexing Strategies (B-Tree, Hash, GIN, Composite indexes)", "Query Optimization & EXPLAIN ANALYZE", "Transactions & ACID Properties", "Concurrency Control & Isolation Levels (Dirty Read, Phantom Read)", "Database Security & Stored Procedures / Triggers", "Sharding & Replication"],
            "major_projects": ["High-throughput Financial Ledger Database with strict ACID transaction guarantees and audit tables."]
        },
        "interview_questions": [
            {"q": "What is the difference between WHERE and HAVING?", "a": "WHERE filters rows before aggregation. HAVING filters grouped rows after aggregation with GROUP BY."},
            {"q": "What are ACID properties in a database?", "a": "Atomicity (all or nothing), Consistency (preserves data validity), Isolation (concurrent transactions don't interfere), Durability (committed changes persist after crashes)."}
        ],
        "learning_resources": ["PostgreSQL Tutorial (postgresqltutorial.com)", "SQLZoo", "Mode Analytics SQL Tutorial", "Use The Index, Luke! by Markus Winand"],
        "next_steps": ["Learn Python or Backend development to connect APIs directly to databases."]
    },

    # ---------------------------------------------------------------------------
    # E. COMPUTER SCIENCE AND IT
    # ---------------------------------------------------------------------------
    "dsa": {
        "id": "dsa",
        "name": "Data Structures & Algorithms",
        "category": "Computer Science and IT",
        "intro": "DSA is the core foundation of computer science and technical software engineering interviews at top tech companies.",
        "definition": "Techniques for storing, organizing, and manipulating data efficiently through optimal computational algorithms.",
        "prerequisites": ["One programming language (Python, C++, or Java)"],
        "learning_time": "12-16 weeks",
        "related_skills": ["python", "c++", "java", "problem solving", "system design"],
        "beginner": {
            "topics": ["Asymptotic Analysis (Big O, Big Theta, Big Omega)", "Arrays & Dynamic Arrays", "Strings & Two-Pointer Technique", "Linked Lists (Singly, Doubly, Circular)", "Stacks & Queues", "Linear Search vs Binary Search", "Basic Sorting (Bubble, Selection, Insertion)"],
            "syntax_guide": "def binary_search(arr, target):\n    low, high = 0, len(arr) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if arr[mid] == target: return mid\n        elif arr[mid] < target: low = mid + 1\n        else: high = mid - 1\n    return -1",
            "code_example": (
                "def binary_search(arr, target):\n"
                "    low, high = 0, len(arr) - 1\n"
                "    while low <= high:\n"
                "        mid = (low + high) // 2\n"
                "        if arr[mid] == target:\n"
                "            return mid\n"
                "        elif arr[mid] < target:\n"
                "            low = mid + 1\n"
                "        else:\n"
                "            high = mid - 1\n"
                "    return -1\n\n"
                "data = [12, 24, 35, 48, 59, 71, 88]\n"
                "idx = binary_search(data, 48)\n"
                "print(f'Element 48 found at index: {idx}')"
            ),
            "expected_output": "Element 48 found at index: 3",
            "exercises": [
                "Implement a Stack using an Array with push, pop, and peek operations.",
                "Reverse a singly linked list iteratively and recursively.",
                "Detect if a linked list contains a cycle (Floyd's Tortoise and Hare algorithm)."
            ]
        },
        "intermediate": {
            "topics": ["Recursion & Backtracking", "Divide and Conquer (Merge Sort, Quick Sort)", "Trees & Binary Search Trees (BST)", "Tree Traversals (Inorder, Preorder, Postorder, Level-order)", "Heaps & Priority Queues", "Hashing & Hash Tables", "Graphs (Adjacency Matrix/List, BFS, DFS)"],
            "assignments": [
                "Implement Lowest Common Ancestor (LCA) in a Binary Tree.",
                "Solve the N-Queens problem using Backtracking.",
                "Find shortest path in an unweighted graph using Breadth First Search."
            ],
            "mini_projects": ["Autocomplete Search Engine using Trie data structure", "Sudoku Solver using Backtracking"]
        },
        "advanced": {
            "topics": ["Dijkstra's & Bellman-Ford Shortest Path", "Minimum Spanning Tree (Kruskal's & Prim's)", "Dynamic Programming (Memoization, Tabulation, Knapsack, LCS)", "Disjoint Set Union (Union-Find)", "Segment Trees & Fenwick Trees", "Bit Manipulation"],
            "major_projects": [
                "GPS Routing Navigation Algorithm simulating city street networks using Dijkstra.",
                "File Compression Utility using Huffman Coding."
            ]
        },
        "interview_questions": [
            {"q": "What is the time complexity of QuickSort in best, average, and worst cases?", "a": "Best: O(n log n), Average: O(n log n), Worst: O(n^2) when array is already sorted or bad pivot chosen."},
            {"q": "What is the difference between BFS and DFS?", "a": "BFS explores level by level using a Queue (O(V+E) time, O(V) space); DFS explores deep into paths using a Stack or Recursion (O(V+E) time, O(V) space for call stack)."}
        ],
        "learning_resources": ["Introduction to Algorithms (CLRS)", "LeetCode & NeetCode 150 roadmap", "Grokking Algorithms by Aditya Bhargava"],
        "next_steps": ["Practice 100+ LeetCode problems across all major patterns to prepare for tech interviews."]
    },

    "cybersecurity": {
        "id": "cybersecurity",
        "name": "Cybersecurity & Information Security",
        "category": "Computer Science and IT",
        "intro": "Cybersecurity focuses on protecting computer systems, networks, devices, and sensitive data from digital attacks and unauthorized access.",
        "definition": "The practice of protecting systems, networks, programs, devices and data from cyber attacks, exploitation, and unauthorized disclosure.",
        "prerequisites": ["Computer networking", "Basic Linux", "Basic programming"],
        "learning_time": "12-16 weeks",
        "related_skills": ["networking", "linux", "python", "ethical hacking", "cloud security"],
        "beginner": {
            "topics": ["CIA Triad (Confidentiality, Integrity, Availability)", "Network Fundamentals (TCP/IP, OSI Model, DNS, Ports)", "Common Threats (Malware, Phishing, Ransomware, Man-in-the-Middle)", "Password Security & Multi-Factor Authentication", "Symmetric vs Asymmetric Encryption basics"],
            "syntax_guide": "# Example basic port scan in Python\nimport socket\ns = socket.socket(socket.AF_INET, socket.SOCK_STREAM)\ns.settimeout(1.0)",
            "code_example": (
                "import hashlib\n\n"
                "def hash_password(password, salt='carrevo_salt_99'):\n"
                "    salted = (password + salt).encode('utf-8')\n"
                "    return hashlib.sha256(salted).hexdigest()\n\n"
                "pwd = 'SecurePassword123!'\n"
                "hashed = hash_password(pwd)\n"
                "print('Original:', pwd)\n"
                "print('SHA-256 Hash:', hashed[:32] + '...')"
            ),
            "expected_output": "Original: SecurePassword123!\nSHA-256 Hash: c7a918a... [truncated secure hash]",
            "exercises": ["Perform a basic ping and traceroute to analyze network hops.", "Inspect SSL/TLS certificate details of a website in the browser."]
        },
        "intermediate": {
            "topics": ["OWASP Top 10 Web Vulnerabilities (SQLi, XSS, CSRF, SSRF, Broken Auth)", "Vulnerability Scanning with Nmap and Wireshark", "Firewalls, IDS, and IPS configuration", "Public Key Infrastructure (PKI, SSL/TLS)", "Linux Security Hardening & Permissions"],
            "assignments": ["Identify and patch SQL injection vulnerability in a sample vulnerable web app.", "Capture and analyze unencrypted HTTP traffic packets in Wireshark."],
            "mini_projects": ["Python Vulnerability Port Scanner", "Network Intrusion Alert Script"]
        },
        "advanced": {
            "topics": ["Penetration Testing Methodology (Recon, Scanning, Exploitation, Post-Exploitation)", "Security Information and Event Management (SIEM)", "Reverse Engineering & Exploit Development", "Incident Response & Digital Forensics", "Zero Trust Architecture & DevSecOps"],
            "major_projects": [
                "Comprehensive Penetration Testing Audit Report on isolated vulnerable lab VM.",
                "Automated Log Analysis & Threat Detection pipeline."
            ]
        },
        "interview_questions": [
            {"q": "What is the difference between symmetric and asymmetric encryption?", "a": "Symmetric encryption uses one shared key for encryption and decryption (AES). Asymmetric encryption uses a public key to encrypt and a private key to decrypt (RSA, ECC)."},
            {"q": "Explain SQL Injection and how to prevent it.", "a": "SQLi occurs when untrusted user input is concatenated directly into SQL queries. Prevent it by using Parameterized Queries (Prepared Statements) or ORMs."}
        ],
        "learning_resources": ["OWASP.org documentation", "TryHackMe & Hack The Box platforms", "CompTIA Security+ Exam Guide"],
        "next_steps": ["Pursue certifications like CompTIA Security+, CEH, or prepare for SOC Analyst / Junior Pen Tester roles."]
    },

    # ---------------------------------------------------------------------------
    # F. ARTIFICIAL INTELLIGENCE AND EMERGING TECHNOLOGIES
    # ---------------------------------------------------------------------------
    "machine_learning": {
        "id": "machine_learning",
        "name": "Machine Learning",
        "category": "Artificial Intelligence and Emerging Technologies",
        "intro": "Machine Learning powers modern predictive systems, recommendation engines, fraud detection, and autonomous applications.",
        "definition": "A branch of artificial intelligence and computer science focused on using data and algorithms to imitate the way humans learn, gradually improving accuracy.",
        "prerequisites": ["Python", "Linear Algebra", "Calculus", "Probability & Statistics"],
        "learning_time": "12-16 weeks",
        "related_skills": ["python", "deep learning", "data science", "scikit-learn", "nlp"],
        "beginner": {
            "topics": ["Supervised vs Unsupervised vs Reinforcement Learning", "Train/Test Split and Cross-Validation", "Linear Regression and Logistic Regression", "Evaluation Metrics (MSE, Accuracy, Precision, Recall, F1, ROC-AUC)", "Scikit-Learn pipeline basics"],
            "syntax_guide": "from sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LogisticRegression\nmodel = LogisticRegression()\nmodel.fit(X_train, y_train)",
            "code_example": (
                "from sklearn.linear_model import LinearRegression\n"
                "import numpy as np\n\n"
                "# Experience (years) vs Salary (in thousands)\n"
                "X = np.array([[1], [2], [3], [4], [5]])\n"
                "y = np.array([45, 50, 60, 72, 85])\n\n"
                "model = LinearRegression()\n"
                "model.fit(X, y)\n"
                "pred = model.predict([[6]])\n"
                "print(f'Predicted Salary for 6 years experience: ${pred[0]:.2f}k')"
            ),
            "expected_output": "Predicted Salary for 6 years experience: $94.60k",
            "exercises": [
                "Train a logistic regression classifier on the Iris dataset.",
                "Calculate Confusion Matrix, Precision, and Recall manually from predicted arrays."
            ]
        },
        "intermediate": {
            "topics": ["Decision Trees & Random Forests", "Support Vector Machines (SVM)", "Gradient Boosting (XGBoost, LightGBM)", "Clustering (K-Means, Hierarchical, DBSCAN)", "Dimensionality Reduction (PCA)", "Feature Engineering & Handling Missing Data"],
            "assignments": ["Build a Customer Churn Prediction model on telecom dataset achieving >85% F1 score.", "Perform customer segmentation using K-Means and visualize clusters with PCA."],
            "mini_projects": ["House Price Prediction App with Streamlit", "Spam Email Detector using Naive Bayes"]
        },
        "advanced": {
            "topics": ["Hyperparameter Optimization (Optuna, GridSearchCV)", "Model Explainability (SHAP, LIME)", "MLOps (MLflow, DVC, Model Registry)", "Model Deployment via FastAPI & Docker", "Concept Drift & Continuous Monitoring"],
            "major_projects": [
                "End-to-end Loan Default Risk Prediction system deployed to cloud with monitoring.",
                "Real-time E-Commerce Recommendation Engine using Matrix Factorization."
            ]
        },
        "interview_questions": [
            {"q": "What is the Bias-Variance tradeoff?", "a": "High bias leads to underfitting (model is too simple). High variance leads to overfitting (model memorizes noise). The goal is finding sweet spot minimizing total error."},
            {"q": "What is the difference between L1 (Lasso) and L2 (Ridge) regularization?", "a": "L1 adds absolute value penalty leading to sparse coefficients (feature selection). L2 adds squared penalty shrinking coefficients smoothly without zeroing them completely."}
        ],
        "learning_resources": ["Andrew Ng's Machine Learning Specialization (Coursera)", "Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow by Aurélien Géron"],
        "next_steps": ["Transition into Deep Learning (Neural Networks, PyTorch) or MLOps."]
    },

    "generative_ai": {
        "id": "generative_ai",
        "name": "Generative AI & Large Language Models",
        "category": "Artificial Intelligence and Emerging Technologies",
        "intro": "Generative AI produces new text, code, images, and audio using massive transformer-based neural network models.",
        "definition": "A subset of artificial intelligence focused on generating new content based on learned data distributions and prompts.",
        "prerequisites": ["Python", "Basic machine learning / deep learning concepts"],
        "learning_time": "6-8 weeks",
        "related_skills": ["python", "nlp", "prompt engineering", "langchain", "machine learning"],
        "beginner": {
            "topics": ["What are LLMs (GPT, Gemini, Claude, LLaMA)", "Tokens and Context Windows", "Prompt Engineering Techniques (Zero-shot, Few-shot, Chain-of-Thought)", "System vs User vs Assistant Messages", "Hallucinations and Factuality Limitations"],
            "syntax_guide": "response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)",
            "code_example": (
                "# Example structured prompt engineering\n"
                "prompt = (\n"
                "    'You are a senior mentor. Explain recursion in 3 bullet points '\\\n"
                "    'using a real-world kitchen cooking analogy. Maximum 60 words.'\n"
                ")\n"
                "print('Structured Prompt:', prompt)"
            ),
            "expected_output": "Structured Prompt: You are a senior mentor. Explain recursion in 3 bullet points using a real-world kitchen cooking analogy. Maximum 60 words.",
            "exercises": ["Write a few-shot prompt that classifies customer reviews into 3 emotion categories.", "Construct a Chain-of-Thought prompt to solve a logic puzzle."]
        },
        "intermediate": {
            "topics": ["Retrieval-Augmented Generation (RAG Architecture)", "Vector Embeddings & Vector Databases (ChromaDB, Pinecone, FAISS)", "LangChain & LlamaIndex Frameworks", "Chunking Strategies & Semantic Search", "Function Calling & Tools"],
            "assignments": ["Build a 'Chat with your PDF' Q&A application using local vector store.", "Create an AI Email Assistant with structured JSON outputs."],
            "mini_projects": ["Document Q&A RAG Bot", "Code Explainer & Refactoring CLI Tool"]
        },
        "advanced": {
            "topics": ["Fine-Tuning LLMs (PEFT, LoRA, QLoRA)", "AI Agents & Autonomous Multi-Agent Workflows", "Evaluation of LLMs (RAGAS framework, hallucination metrics)", "Guardrails & AI Safety (NeMo Guardrails, Prompt Injection Defense)", "Local LLM Deployment (Ollama, vLLM)"],
            "major_projects": [
                "Enterprise Customer Support AI Agent with CRM database integration, human escalation, and RAG.",
                "Autonomous Research Agent that crawls documents, synthesizes reports, and cites references."
            ]
        },
        "interview_questions": [
            {"q": "What is RAG and why is it preferred over fine-tuning for domain knowledge?", "a": "Retrieval-Augmented Generation fetches up-to-date relevant external text chunks at query time and passes them into LLM prompt context. It avoids expensive model retraining and allows source citation."},
            {"q": "How does Attention mechanism work in Transformers?", "a": "Self-attention computes dynamic weights between every token and every other token in a sequence using Query, Key, and Value vectors, allowing model to capture long-range contextual relationships."}
        ],
        "learning_resources": ["DeepLearning.AI Short Courses", "Hugging Face NLP Course", "LangChain Documentation"],
        "next_steps": ["Build production AI agent systems or fine-tune open models with Hugging Face."]
    },

    # ---------------------------------------------------------------------------
    # G. DATA AND ANALYTICS
    # ---------------------------------------------------------------------------
    "data_analytics": {
        "id": "data_analytics",
        "name": "Data Analytics & Business Intelligence",
        "category": "Data and Analytics",
        "intro": "Data Analytics transforms raw datasets into actionable insights, dashboards, and strategic business decisions.",
        "definition": "The science of analyzing raw data to make conclusions, find patterns, and inform organizational strategy.",
        "prerequisites": ["Basic math & Excel familiarity"],
        "learning_time": "8-10 weeks",
        "related_skills": ["sql", "excel", "power bi", "tableau", "python for data analysis"],
        "beginner": {
            "topics": ["Data Analytics Lifecycle", "Descriptive vs Diagnostic vs Predictive vs Prescriptive", "Excel Fundamentals (VLOOKUP, XLOOKUP, Pivot Tables)", "Data Cleaning Principles", "Basic Bar, Line, and Pie Charts"],
            "syntax_guide": "=XLOOKUP(lookup_value, lookup_array, return_array, \"Not Found\")",
            "code_example": (
                "import pandas as pd\n\n"
                "data = {'Quarter': ['Q1', 'Q2', 'Q3', 'Q4'], 'Sales': [12000, 15500, 14200, 19800]}\n"
                "df = pd.DataFrame(data)\n"
                "growth = df['Sales'].pct_change() * 100\n"
                "df['Growth%'] = growth.round(1)\n"
                "print(df.to_string(index=False))"
            ),
            "expected_output": "Quarter  Sales  Growth%\n     Q1  12000      NaN\n     Q2  15500     29.2\n     Q3  14200     -8.4\n     Q4  19800     39.4",
            "exercises": ["Clean a messy CSV file with missing dates and duplicate rows.", "Calculate monthly revenue churn rate."]
        },
        "intermediate": {
            "topics": ["SQL for Analytics (Aggregations, Window Functions, cohort analysis)", "Power BI / Tableau Dashboard Creation", "Data Modeling (Star Schema & Snowflake Schema)", "DAX Formulas in Power BI", "Exploratory Data Analysis (EDA) with Python Pandas & Seaborn"],
            "assignments": ["Build an Interactive Executive Sales Dashboard in Power BI with KPI cards and slicers.", "Perform exploratory data analysis on a retail dataset."],
            "mini_projects": ["E-Commerce Customer Lifetime Value Dashboard", "Human Resources Employee Turnover Dashboard"]
        },
        "advanced": {
            "topics": ["A/B Testing & Hypothesis Testing (t-tests, chi-square, p-values)", "Statistical Process Control", "Automated Reporting Pipelines", "Stakeholder Presentation & Data Storytelling"],
            "major_projects": ["End-to-End Enterprise BI Solution with SQL database warehouse, ETL pipeline, and real-time Power BI dashboard."]
        },
        "interview_questions": [
            {"q": "What is the difference between Star Schema and Snowflake Schema?", "a": "Star Schema has a central fact table connected directly to denormalized dimension tables (faster queries). Snowflake Schema normalizes dimension tables into sub-dimensions (saves storage, more joins)."}
        ],
        "learning_resources": ["Storytelling with Data by Cole Nussbaumer Knaflic", "Microsoft Learn Power BI Data Analyst path", "Alex The Analyst YouTube roadmap"],
        "next_steps": ["Master SQL window functions and build a 3-project portfolio on GitHub/NovyPro."]
    },

    # ---------------------------------------------------------------------------
    # H. DESIGN AND CREATIVITY
    # ---------------------------------------------------------------------------
    "ui_ux_design": {
        "id": "ui_ux_design",
        "name": "UI/UX Design",
        "category": "Design and Creativity",
        "intro": "UI/UX Design crafts intuitive, accessible, and delightful digital user interfaces and user experiences.",
        "definition": "User Interface (UI) and User Experience (UX) design combine psychology, aesthetics, and usability to create human-centered digital products.",
        "prerequisites": ["Empathy, visual observation, interest in technology & psychology"],
        "learning_time": "8-12 weeks",
        "related_skills": ["figma", "wireframing", "prototyping", "user research", "web design"],
        "beginner": {
            "topics": ["Difference between UI and UX", "Design Thinking Process (Empathize, Define, Ideate, Prototype, Test)", "Visual Design Fundamentals (Color Theory, Contrast, Typography, Spacing)", "Figma Interface & Basic Tools", "Wireframing (Low-fidelity sketches)"],
            "syntax_guide": "8pt Grid System: spacing values increment in multiples of 8 (8px, 16px, 24px, 32px, 48px).",
            "code_example": (
                "/* UI Design Typography Hierarchy */\n"
                "h1 { font-size: 32px; line-height: 40px; font-weight: 700; }\n"
                "h2 { font-size: 24px; line-height: 32px; font-weight: 600; }\n"
                "p  { font-size: 16px; line-height: 24px; font-weight: 400; color: #475569; }"
            ),
            "expected_output": "Clean, proportional typography scale with comfortable readability.",
            "exercises": ["Conduct a UX teardown of your favorite mobile app, identifying 3 friction points.", "Create a low-fidelity wireframe for a coffee shop ordering app in Figma."]
        },
        "intermediate": {
            "topics": ["High-Fidelity Prototyping & Micro-interactions in Figma", "Figma Components, Variants, and Auto-Layout", "User Personas & Customer Journey Maps", "Usability Testing & Heuristic Evaluation (Nielsen's 10 Heuristics)", "Design Systems & Style Guides"],
            "assignments": ["Build a complete Design System in Figma with buttons, inputs, modals, and color tokens.", "Create an interactive mobile app prototype with transitions."],
            "mini_projects": ["Fintech Banking Mobile App UI", "Travel Booking Responsive Website"]
        },
        "advanced": {
            "topics": ["Information Architecture & Card Sorting", "Web Content Accessibility Guidelines (WCAG 2.1 AA/AAA)", "Design Handoff to Engineers", "A/B Testing & Quantitative UX Metrics (SUS, CSAT, Task Completion Rate)"],
            "major_projects": ["Comprehensive End-to-End Case Study with user research, persona creation, wireframes, testing, and high-fidelity Figma prototype."]
        },
        "interview_questions": [
            {"q": "Walk me through your design process for a new feature.", "a": "1. Understand user and business goals. 2. User research and persona alignment. 3. Wireframing and information architecture. 4. High-fidelity prototyping and design system alignment. 5. Usability testing and iterative refinement."},
            {"q": "What is the difference between Auto Layout and Constraints in Figma?", "a": "Constraints dictate how an element behaves when its parent frame resizes. Auto Layout creates dynamic, responsive containers that automatically adjust sizing based on their content."}
        ],
        "learning_resources": ["Refactoring UI by Adam Wathan & Steve Schoger", "The Design of Everyday Things by Don Norman", "Nielsen Norman Group (nngroup.com)"],
        "next_steps": ["Publish 2-3 detailed case studies on Behance or a personal portfolio website."]
    },

    # ---------------------------------------------------------------------------
    # K. SOFT SKILLS AND PERSONAL DEVELOPMENT
    # ---------------------------------------------------------------------------
    "communication_skills": {
        "id": "communication_skills",
        "name": "Communication & Professional Soft Skills",
        "category": "Soft Skills and Personal Development",
        "intro": "Clear, confident communication is the single greatest career accelerator for developers, managers, and technical professionals.",
        "definition": "The ability to convey information, listen actively, influence stakeholders, collaborate in teams, and resolve conflicts effectively.",
        "prerequisites": ["None"],
        "learning_time": "Ongoing continuous improvement",
        "related_skills": ["public speaking", "leadership", "interview preparation", "teamwork"],
        "beginner": {
            "topics": ["Active Listening Techniques", "7 Cs of Communication (Clear, Concise, Concrete, Correct, Coherent, Complete, Courteous)", "Non-Verbal Communication & Body Language", "Writing Professional Emails", "Structuring Thoughts with the Pyramid Principle"],
            "syntax_guide": "Email structure: Clear subject line -> Context (1 sentence) -> The Ask/Update -> Bullet points -> Next step / Deadline.",
            "code_example": (
                "Subject: Project Carrevo — Status Update & Design Review (Due Friday)\n\n"
                "Hi Team,\n\n"
                "Here is our progress on the Carrevo platform:\n"
                "- Completed: Authentication, local knowledge engine, and PostgreSQL integration.\n"
                "- In Progress: UI overhaul and automated regression tests.\n"
                "- Action Required: Please review the attached prototype by Friday 5 PM.\n\n"
                "Best regards,\n"
                "Carrevo Team"
            ),
            "expected_output": "High-clarity, professional executive communication.",
            "exercises": ["Summarize a 3-page technical article into a 50-word executive summary.", "Practice introducing yourself in 60 seconds (Elevator Pitch)."]
        },
        "intermediate": {
            "topics": ["Presenting Technical Ideas to Non-Technical Audiences", "Handling Difficult Conversations & Constructive Feedback", "Cross-functional Team Collaboration", "Conflict Resolution Frameworks", "Effective Meeting Facilitation"],
            "assignments": ["Record a 3-minute video explaining how an API works to someone without technical background.", "Draft a constructive code review comment explaining a bug without discouraging the author."],
            "mini_projects": ["Team Retrospective Presentation", "Conflict Resolution Action Plan"]
        },
        "advanced": {
            "topics": ["Executive Presence & Stakeholder Negotiation", "Public Speaking & Keynote Presentations", "Mentorship and Empathetic Leadership", "Strategic Influence without Formal Authority"],
            "major_projects": ["Deliver a 15-minute technical workshop or lightning talk to peers with Q&A session."]
        },
        "interview_questions": [
            {"q": "Tell me about a time you had a conflict with a team member and how you resolved it.", "a": "Use the STAR method (Situation, Task, Action, Result). Focus on depersonalizing the conflict, focusing on data and shared project goals, active listening, and finding a win-win compromise."}
        ],
        "learning_resources": ["Crucial Conversations by Kerry Patterson", "How to Win Friends and Influence People by Dale Carnegie", "TED Talks on Communication"],
        "next_steps": ["Practice speaking in public, lead a project meeting, and ask for regular feedback."]
    }
}

try:
    from knowledge.courses_data_part2 import COURSES_DATA_PART2
    COURSES_DATA.update(COURSES_DATA_PART2)
except ImportError:
    pass
