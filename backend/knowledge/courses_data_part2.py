"""
Carrevo - Extended Course Knowledge Base (Part 2)
Comprehensive educational modules covering programming languages, frameworks,
databases, computer science fundamentals, data analytics, cloud, and professional skills.
"""

COURSES_DATA_PART2 = {
    "csharp": {
        "id": "csharp",
        "name": "C# & .NET",
        "category": "Programming Languages",
        "intro": "Modern, type-safe, object-oriented language developed by Microsoft for enterprise, web, mobile, and game development.",
        "definition": "C# is a high-level, multi-paradigm programming language running on the .NET runtime with strong typing, garbage collection, and async capabilities.",
        "prerequisites": ["Basic computer literacy", "Understanding of programming concepts"],
        "learning_time": "8-12 weeks",
        "related_skills": [".NET Core", "ASP.NET", "Entity Framework", "SQL", "Azure"],
        "next_steps": ["Build ASP.NET Core Web APIs", "Learn Entity Framework Core", "Explore Unity for game development"],
        "beginner": {
            "topics": ["C# syntax, variables, and data types", "Control flow (if, switch expressions, loops)", "Methods, parameters, and return types", "Classes, objects, constructors, and properties", "Arrays, Lists, and Dictionaries"],
            "syntax_guide": "Use PascalCase for methods and classes, camelCase for local variables. Top-level statements are supported in modern C#.",
            "code_example": (
                "using System;\n"
                "using System.Collections.Generic;\n\n"
                "class Program {\n"
                "    static void Main() {\n"
                "        var students = new List<string> { \"Alice\", \"Bob\", \"Charlie\" };\n"
                "        foreach (var s in students) {\n"
                "            Console.WriteLine($\"Welcome, {s}!\");\n"
                "        }\n"
                "    }\n"
                "}"
            ),
            "expected_output": "Welcome, Alice!\nWelcome, Bob!\nWelcome, Charlie!",
            "exercises": [
                "Create a Student class with Name, Age, and GPA properties and a method to check honors standing.",
                "Write a console program that calculates the factorial of a user-entered integer."
            ]
        },
        "intermediate": {
            "topics": ["Interfaces and Polymorphism", "LINQ (Language Integrated Query)", "Asynchronous Programming with async/await", "Generics and Collections", "Exception Handling with custom exceptions"],
            "assignments": ["Build a console-based Inventory Management System using LINQ queries for filtering and aggregation."],
            "mini_projects": ["Student Management Console App", "Currency Converter with Async Web API Calls"]
        },
        "advanced": {
            "topics": ["ASP.NET Core Web API architecture", "Entity Framework Core Code-First Migrations", "Dependency Injection and Middleware", "Microservices communication with gRPC and RabbitMQ"],
            "major_projects": ["Full-Stack E-Commerce REST API with JWT Auth, EF Core, and PostgreSQL"]
        },
        "interview_questions": [
            {"q": "What is the difference between value types and reference types in C#?", "a": "Value types (int, bool, struct) store data directly on the stack and copy values on assignment. Reference types (class, string, object) store a memory address pointer on the stack pointing to heap memory."},
            {"q": "Explain how async/await works under the hood in C#.", "a": "The compiler transforms async methods into a state machine implementing IAsyncStateMachine, allowing thread yields during I/O operations without blocking."}
        ],
        "learning_resources": ["Microsoft Learn C# Documentation", "C# in a Nutshell by Joseph Albahari", "Pro C# 10 with .NET 6 by Andrew Troelsen"]
    },
    "go": {
        "id": "go",
        "name": "Go (Golang)",
        "category": "Programming Languages",
        "intro": "Open-source programming language developed by Google that makes it easy to build simple, reliable, and high-performance concurrent software.",
        "definition": "Go is a statically typed, compiled language featuring CSP-style concurrency (goroutines and channels), structural typing, and automatic memory management.",
        "prerequisites": ["Basic understanding of programming logic"],
        "learning_time": "6-10 weeks",
        "related_skills": ["Docker", "Kubernetes", "Microservices", "gRPC", "PostgreSQL"],
        "next_steps": ["Build high-throughput REST APIs with Gin", "Explore Kubernetes operator development", "Learn gRPC microservices"],
        "beginner": {
            "topics": ["Go syntax, variables, and constants", "Control structures (for, if, switch)", "Functions, multiple return values, and naked returns", "Slices, arrays, and maps", "Structs and pointer receivers"],
            "syntax_guide": "Go enforces formatting via gofmt. Semicolons are inserted automatically. Capitalized identifiers are exported (public); lowercase are package-private.",
            "code_example": (
                "package main\n\n"
                "import \"fmt\"\n\n"
                "func main() {\n"
                "    languages := []string{\"Go\", \"Python\", \"Rust\"}\n"
                "    for idx, lang := range languages {\n"
                "        fmt.Printf(\"%d: %s\\n\", idx+1, lang)\n"
                "    }\n"
                "}"
            ),
            "expected_output": "1: Go\n2: Python\n3: Rust",
            "exercises": [
                "Write a Go function that takes a slice of integers and returns the minimum, maximum, and average.",
                "Create a Book struct with Title and Author, and write a method that formats a display string."
            ]
        },
        "intermediate": {
            "topics": ["Goroutines and Channels for concurrency", "Select statements and timeouts", "Interfaces and implicit implementation", "Error handling as values (no try/catch)", "Package structure and go modules"],
            "assignments": ["Build a concurrent web crawler that fetches URLs concurrently using a pool of 5 worker goroutines and sync.WaitGroup."],
            "mini_projects": ["Concurrent URL Status Checker", "CLI Task Manager with JSON Persistence"]
        },
        "advanced": {
            "topics": ["Context package for cancellation and deadlines", "gRPC and Protocol Buffers services", "Profiling and benchmarking with pprof", "High-throughput REST API using Gin or Fiber"],
            "major_projects": ["Distributed Key-Value Store with Raft Consensus or Redis Wire Protocol Compatibility"]
        },
        "interview_questions": [
            {"q": "What is a goroutine and how does it differ from an OS thread?", "a": "A goroutine is a lightweight thread of execution managed by the Go runtime scheduler (M:N scheduling), starting with only 2KB of stack space compared to 1-2MB for an OS thread."},
            {"q": "Explain buffered vs unbuffered channels in Go.", "a": "An unbuffered channel blocks the sender until a receiver is ready (synchronous handoff). A buffered channel allows sending without blocking until the buffer capacity is reached."}
        ],
        "learning_resources": ["Tour of Go (tour.golang.org)", "The Go Programming Language by Donovan & Kernighan", "Effective Go Guide"]
    },
    "rust": {
        "id": "rust",
        "name": "Rust",
        "category": "Programming Languages",
        "intro": "Systems programming language focused on safety, speed, and fearless concurrency without requiring a garbage collector.",
        "definition": "Rust is a statically-typed systems language that enforces memory safety through an ownership model with compile-time borrow checking.",
        "prerequisites": ["Experience with at least one programming language (C, C++, or Python)"],
        "learning_time": "10-14 weeks",
        "related_skills": ["WebAssembly", "Systems Programming", "Linux", "Concurrency"],
        "next_steps": ["Build CLI utilities with clap", "Write fast web services with Axum or Actix-web", "Compile to WebAssembly"],
        "beginner": {
            "topics": ["Cargo package manager and project structure", "Variables, immutability by default, and shadowing", "Data types, tuples, and arrays", "Functions and control flow (if expressions, loop, while, for)", "The Ownership system: move semantics, clones, and drops"],
            "syntax_guide": "Variables are immutable by default: use 'let mut' to make them mutable. Expressions evaluate to values when ending without a semicolon.",
            "code_example": (
                "fn main() {\n"
                "    let numbers = vec![1, 2, 3, 4, 5];\n"
                "    let sum: i32 = numbers.iter().sum();\n"
                "    println!(\"Sum of numbers: {}\", sum);\n"
                "}"
            ),
            "expected_output": "Sum of numbers: 15",
            "exercises": [
                "Write a function that calculates the median of a vector of f64 values.",
                "Demonstrate ownership transfer by writing a function that takes a String and another that borrows it with &str."
            ]
        },
        "intermediate": {
            "topics": ["References and Borrowing (& and &mut)", "Slices and lifetimes basics", "Structs and methods (impl blocks)", "Enums and Pattern Matching with 'match' and 'if let'", "Result and Option types for bulletproof error handling"],
            "assignments": ["Build a command-line search tool that mimics basic 'grep' functionality using standard library file I/O."],
            "mini_projects": ["CLI File Word Counter", "Simple In-Memory Cache with HashMaps"]
        },
        "advanced": {
            "topics": ["Explicit Lifetime Annotations ('a)", "Traits and Generics with Trait Bounds", "Smart Pointers: Box, Rc, Arc, and RefCell", "Async Rust with Tokio runtime and Axum web framework"],
            "major_projects": ["High-Performance Multi-Threaded HTTP Server with Zero Unsafe Code"]
        },
        "interview_questions": [
            {"q": "What are Rust's three rules of Ownership?", "a": "1. Each value in Rust has an owner. 2. There can only be one owner at a time. 3. When the owner goes out of scope, the value is dropped."},
            {"q": "What is the difference between Rc<T> and Arc<T>?", "a": "Rc<T> is a single-threaded reference-counting pointer. Arc<T> is an atomic reference-counting pointer safe for concurrent sharing across threads."}
        ],
        "learning_resources": ["The Rust Programming Language Book (doc.rust-lang.org/book)", "Rust by Example", "Rustlings Practice Suite"]
    },
    "php": {
        "id": "php",
        "name": "PHP & Modern Web Development",
        "category": "Web Development",
        "intro": "Server-side scripting language powering over 75% of the web, modern web applications, APIs, and content management systems like WordPress.",
        "definition": "PHP is an interpreted, object-oriented server scripting language designed for web development with rapid prototyping and broad hosting compatibility.",
        "prerequisites": ["HTML and CSS basics"],
        "learning_time": "6-10 weeks",
        "related_skills": ["Laravel", "MySQL", "Composer", "REST APIs", "WordPress"],
        "next_steps": ["Learn the Laravel framework", "Master Composer dependency management", "Build REST APIs"],
        "beginner": {
            "topics": ["PHP syntax, variables ($var), and data types", "Control structures (if/else, switch, loops)", "Associative and indexed arrays", "Functions and variable scope", "Handling form GET and POST submissions"],
            "syntax_guide": "Variables start with a dollar sign ($). Strings can be concatenated with the dot operator (.). Arrays support key-value pairs via =>.",
            "code_example": (
                "<?php\n"
                "$fruits = ['apple' => '$1.20', 'banana' => '$0.50', 'orange' => '$0.80'];\n"
                "foreach ($fruits as $fruit => $price) {\n"
                "    echo ucfirst($fruit) . \": \" . $price . \"\\n\";\n"
                "}\n"
                "?>"
            ),
            "expected_output": "Apple: $1.20\nBanana: $0.50\nOrange: $0.80",
            "exercises": [
                "Build a PHP contact form handler that sanitizes user input and validates email format.",
                "Create a script that connects to MySQL using PDO and fetches a list of users."
            ]
        },
        "intermediate": {
            "topics": ["Object-Oriented PHP (Classes, Inheritance, Interfaces)", "PDO (PHP Data Objects) and prepared statements against SQL injection", "Sessions, Cookies, and User Authentication", "Composer dependency manager and PSR standards (PSR-4, PSR-12)"],
            "assignments": ["Build a complete CRUD user management application using PDO and prepared statements."],
            "mini_projects": ["User Authentication Portal with Password Hashing", "Blog Post CRUD App with PDO"]
        },
        "advanced": {
            "topics": ["Laravel Framework (Routing, Eloquent ORM, Blade, Middleware)", "Building RESTful APIs with Laravel Sanctum authentication", "Queue workers, Redis caching, and Event Broadcasting in Laravel"],
            "major_projects": ["Full-Stack Laravel E-Commerce Platform with Stripe Checkout and Admin Dashboard"]
        },
        "interview_questions": [
            {"q": "Why should you use PDO instead of mysql_* functions in PHP?", "a": "PDO supports prepared statements which prevent SQL injection, supports multiple database drivers, and provides object-oriented error handling with exceptions."},
            {"q": "What is PSR-4 in modern PHP?", "a": "PSR-4 is the autoloading standard that maps namespace prefixes to file system directory paths, allowing Composer to automatically load classes without manual require statements."}
        ],
        "learning_resources": ["PHP Official Manual (php.net)", "Laracasts PHP & Laravel Tutorials", "PHP: The Right Way"]
    },
    "kotlin": {
        "id": "kotlin",
        "name": "Kotlin & Android Development",
        "category": "Programming Languages & Mobile",
        "intro": "Modern, expressive language developed by JetBrains, fully interoperable with Java, and Google's official preferred language for Android development.",
        "definition": "Kotlin is a statically-typed, cross-platform language that combines object-oriented and functional programming with built-in null safety and coroutines.",
        "prerequisites": ["Basic OOP knowledge (Java, C++, or Python)"],
        "learning_time": "8-12 weeks",
        "related_skills": ["Android Jetpack", "Jetpack Compose", "Coroutines", "Room Database"],
        "next_steps": ["Build Android apps with Jetpack Compose", "Learn Kotlin Coroutines and StateFlow", "Explore Kotlin Multiplatform (KMP)"],
        "beginner": {
            "topics": ["Kotlin syntax, val (immutable) vs var (mutable)", "Null safety with nullable types (?) and safe calls (?.)", "Control flow (if expressions, when expressions, for/while)", "Functions, default parameters, and named arguments", "Classes, primary constructors, and data classes"],
            "syntax_guide": "Semicolons are optional. Val indicates read-only reference; var indicates reassignable variable. Data classes auto-generate equals(), hashCode(), and toString().",
            "code_example": (
                "data class User(val id: Int, val name: String, val email: String?)\n\n"
                "fun main() {\n"
                "    val users = listOf(\n"
                "        User(1, \"Alice\", \"alice@test.com\"),\n"
                "        User(2, \"Bob\", null)\n"
                "    )\n"
                "    for (u in users) {\n"
                "        val contact = u.email ?: \"No email provided\"\n"
                "        println(\"${u.name}: $contact\")\n"
                "    }\n"
                "}"
            ),
            "expected_output": "Alice: alice@test.com\nBob: No email provided",
            "exercises": [
                "Create a data class Book and write a function that filters a list of books by author using list extension functions.",
                "Use the 'when' expression to write a grade evaluator returning A, B, C, or F."
            ]
        },
        "intermediate": {
            "topics": ["Lambdas, higher-order functions, and extension functions", "Kotlin Coroutines for asynchronous and background execution", "Flow API for reactive streaming data", "Jetpack Compose declarative UI building basics"],
            "assignments": ["Build a simple Android app that fetches weather data asynchronously with Retrofit and Coroutines and displays it with Jetpack Compose."],
            "mini_projects": ["Crypto Price Tracker App", "Task List with Room Local Database"]
        },
        "advanced": {
            "topics": ["Clean Architecture & MVVM pattern in Android", "Dependency Injection with Hilt / Dagger", "StateFlow and SharedFlow lifecycle management", "Kotlin Multiplatform (KMP) shared business logic for iOS and Android"],
            "major_projects": ["Production Android Social Media Feed with Jetpack Compose, Hilt, Room, and Retrofit"]
        },
        "interview_questions": [
            {"q": "How does Kotlin achieve null safety compared to Java?", "a": "Kotlin distinguishes nullable types (String?) from non-nullable types (String) at compile time, preventing NullPointerExceptions through compiler enforcement of safe calls (?.) and the Elvis operator (?:)."},
            {"q": "What is the difference between launch and async in Kotlin Coroutines?", "a": "Launch returns a Job and is designed for fire-and-forget background work. Async returns a Deferred<T> which yields a result via .await()."}
        ],
        "learning_resources": ["Kotlin Official Documentation (kotlinlang.org)", "Android Developers Jetpack Compose Course", "Atomic Kotlin by Bruce Eckel"]
    },
    "swift": {
        "id": "swift",
        "name": "Swift & iOS Development",
        "category": "Programming Languages & Mobile",
        "intro": "Fast, safe, modern programming language created by Apple for building apps on iOS, iPadOS, macOS, watchOS, and tvOS.",
        "definition": "Swift is a compiled multi-paradigm programming language developed by Apple emphasizing safety, speed, and modern software design patterns.",
        "prerequisites": ["Mac computer with Xcode installed", "Basic programming fundamentals"],
        "learning_time": "8-12 weeks",
        "related_skills": ["SwiftUI", "UIKit", "CoreData", "Combine", "App Store Publishing"],
        "next_steps": ["Master SwiftUI declarative UI", "Learn Combine and async/await", "Publish an app to the App Store"],
        "beginner": {
            "topics": ["Swift syntax, let (constant) vs var (variable)", "Optionals and optional binding (if let, guard let)", "Arrays, Dictionaries, and Sets", "Functions, argument labels, and return values", "Structs vs Classes and mutating methods"],
            "syntax_guide": "Use 'let' for constants and 'var' for variables. Swift prefers structs over classes for data models (value semantics).",
            "code_example": (
                "struct Task {\n"
                "    let id: Int\n"
                "    let title: String\n"
                "    var isCompleted: Bool\n"
                "}\n\n"
                "var todos = [\n"
                "    Task(id: 1, title: \"Review Carrevo code\", isCompleted: true),\n"
                "    Task(id: 2, title: \"Test iOS app\", isCompleted: false)\n"
                "]\n\n"
                "for t in todos {\n"
                "    let status = t.isCompleted ? \"Done\" : \"Pending\"\n"
                "    print(\"[\\(status)] \\(t.title)\")\n"
                "}"
            ),
            "expected_output": "[Done] Review Carrevo code\n[Pending] Test iOS app",
            "exercises": [
                "Write a Swift function that safely unwraps an optional String using 'guard let' and prints it uppercase.",
                "Create a BankAccount class with deposit and withdraw methods that validate balance limits."
            ]
        },
        "intermediate": {
            "topics": ["SwiftUI declarative UI framework basics (View, Body, State)", "Swift Concurrency: async/await, Tasks, and Actors", "Protocols and Protocol-Oriented Programming", "Networking with URLSession and Codable JSON parsing"],
            "assignments": ["Build a multi-screen SwiftUI Recipe app that fetches recipes from an API and supports bookmarking."],
            "mini_projects": ["SwiftUI Weather App", "Daily Habit Tracker with CoreData"]
        },
        "advanced": {
            "topics": ["MVVM Architecture with @Observable and SwiftUI", "Combine framework for reactive event streams", "Local persistence with SwiftData / CoreData", "In-App Purchases (StoreKit 2) and App Store submission process"],
            "major_projects": ["Production iOS Expense Manager with SwiftData, Charts, and Biometric Authentication"]
        },
        "interview_questions": [
            {"q": "What is the difference between Structs and Classes in Swift?", "a": "Structs are value types copied upon assignment, stored on the stack, and don't support inheritance. Classes are reference types shared across pointers, stored on the heap, and support inheritance and deinitializers."},
            {"q": "What is an Actor in modern Swift?", "a": "An Actor is a reference type that protects its mutable state by synchronizing access, preventing data races in concurrent multi-threaded code."}
        ],
        "learning_resources": ["100 Days of SwiftUI by Paul Hudson (Hacking with Swift)", "Apple Developer Swift Documentation", "Swift Programming: The Big Nerd Ranch Guide"]
    },
    "flutter": {
        "id": "flutter",
        "name": "Flutter & Dart",
        "category": "Mobile & App Development",
        "intro": "Google's UI toolkit for building natively compiled, beautiful applications for mobile, web, and desktop from a single codebase.",
        "definition": "Flutter is an open-source cross-platform framework rendering UI widgets directly on a Skia/Impeller canvas using the Dart language.",
        "prerequisites": ["Basic OOP programming (JavaScript, Python, Java, or C++)"],
        "learning_time": "8-12 weeks",
        "related_skills": ["Dart", "Riverpod", "Firebase", "REST APIs", "Mobile UI"],
        "next_steps": ["Master state management with Riverpod or BLoC", "Integrate Firebase auth and Firestore", "Deploy to Google Play and Apple App Store"],
        "beginner": {
            "topics": ["Dart language basics (variables, functions, classes, async/await)", "Flutter widget tree: StatelessWidget vs StatefulWidget", "Core layout widgets: Container, Column, Row, Stack, ListView", "Handling user gestures and navigation between screens", "Theming and Material Design components"],
            "syntax_guide": "Everything in Flutter is a widget. Build methods return widget trees. Use 'const' constructors wherever possible to optimize re-renders.",
            "code_example": (
                "import 'package:flutter/material.dart';\n\n"
                "class GreetingCard extends StatelessWidget {\n"
                "  final String name;\n"
                "  const GreetingCard({super.key, required this.name});\n\n"
                "  @override\n"
                "  Widget build(BuildContext context) {\n"
                "    return Container(\n"
                "      padding: const EdgeInsets.all(16),\n"
                "      decoration: BoxDecoration(\n"
                "        color: Colors.indigo.shade50,\n"
                "        borderRadius: BorderRadius.circular(12),\n"
                "      ),\n"
                "      child: Text('Welcome to Carrevo, $name!', style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold)),\n"
                "    );\n"
                "  }\n"
                "}"
            ),
            "expected_output": "Renders an indigo card with 'Welcome to Carrevo, [Name]!' in mobile app UI.",
            "exercises": [
                "Build a Flutter counter application that increments and decrements a count with reset option.",
                "Create a responsive profile screen with an avatar, user bio, and a list of contact icons."
            ]
        },
        "intermediate": {
            "topics": ["State management with Riverpod or Provider", "REST API integration using Dio / http and JSON model serialization", "Local storage with SharedPreferences and Hive", "Custom animations with AnimatedContainer and Hero transitions"],
            "assignments": ["Build an E-Commerce product catalog with search, category filtering, and shopping cart state using Riverpod."],
            "mini_projects": ["Crypto Live Tracker", "Notes App with Local Hive Persistence"]
        },
        "advanced": {
            "topics": ["BLoC (Business Logic Component) pattern and Clean Architecture", "Firebase Authentication, Firestore, and Push Notifications (FCM)", "Platform Channels for native iOS/Android hardware access", "CI/CD automated app builds using Fastlane and GitHub Actions"],
            "major_projects": ["Complete Ride-Sharing or Food Delivery App with Live Google Maps Tracking and Stripe Payments"]
        },
        "interview_questions": [
            {"q": "What is the difference between Hot Reload and Hot Restart in Flutter?", "a": "Hot Reload injects updated source code directly into the running Dart VM preserving state in milliseconds. Hot Restart destroys the existing state and restarts the app from scratch."},
            {"q": "How does Flutter's rendering engine work differently from React Native?", "a": "React Native bridges JS calls to native platform UI widgets. Flutter does not use native platform widgets; it draws every pixel directly onto the screen canvas using Skia/Impeller."}
        ],
        "learning_resources": ["Flutter Official Docs (docs.flutter.dev)", "Flutter & Dart - The Complete Guide by Maximilian Schwarzmuller", "Reso Coder Flutter Tutorials"]
    },
    "react_native": {
        "id": "react_native",
        "name": "React Native",
        "category": "Mobile & App Development",
        "intro": "Framework for building native Android and iOS mobile applications using React and JavaScript/TypeScript.",
        "definition": "React Native translates React component JSX into native mobile views on iOS and Android via a native bridge / JSI architecture.",
        "prerequisites": ["Solid React and JavaScript/TypeScript fundamentals"],
        "learning_time": "8-12 weeks",
        "related_skills": ["React", "TypeScript", "Expo", "Redux", "Mobile UI"],
        "next_steps": ["Build production apps with Expo EAS", "Implement animations with Reanimated", "Publish to App Store and Google Play"],
        "beginner": {
            "topics": ["Core components: View, Text, Image, ScrollView, FlatList", "Styling with StyleSheet and Flexbox", "Touchables and Pressable components", "Navigation with React Navigation (Stack and Tabs)", "Setting up projects with Expo CLI"],
            "syntax_guide": "HTML tags like <div> and <p> are replaced by <View> and <Text>. CSS styles are passed as JavaScript objects via StyleSheet.create().",
            "code_example": (
                "import React from 'react';\n"
                "import { View, Text, StyleSheet, FlatList } from 'react-native';\n\n"
                "const skills = ['React', 'TypeScript', 'Node.js', 'PostgreSQL'];\n\n"
                "export default function SkillsList() {\n"
                "  return (\n"
                "    <View style={styles.container}>\n"
                "      <FlatList\n"
                "        data={skills}\n"
                "        keyExtractor={(item) => item}\n"
                "        renderItem={({ item }) => <Text style={styles.item}>â€¢ {item}</Text>}\n"
                "      />\n"
                "    </View>\n"
                "  );\n"
                "}\n\n"
                "const styles = StyleSheet.create({\n"
                "  container: { flex: 1, padding: 20, backgroundColor: '#0a0e1a' },\n"
                "  item: { color: '#ffffff', fontSize: 16, marginVertical: 6 }\n"
                "});"
            ),
            "expected_output": "Renders a dark-themed native mobile view with bulleted skill list items.",
            "exercises": [
                "Build a simple calculator UI in React Native using Flexbox layout.",
                "Create a responsive card component that toggles extra detail on press using Pressable."
            ]
        },
        "intermediate": {
            "topics": ["React Navigation 6 (Stack, Bottom Tabs, Drawer)", "State management with Zustand or Redux Toolkit", "Networking with Axios and caching with React Query", "AsyncStorage for local persistence", "Accessing camera, geolocation, and push notifications with Expo APIs"],
            "assignments": ["Build an Instagram-style photo sharing mobile app with image picking, filters, and local caching."],
            "mini_projects": ["Fitness Workout Log", "Mobile E-Commerce Catalog with Cart"]
        },
        "advanced": {
            "topics": ["React Native New Architecture (TurboModules, Fabric, JSI)", "Smooth 60fps animations with React Native Reanimated and Gesture Handler", "Offline-first sync with WatermelonDB or SQLite", "Automated deployment with EAS Build and Submit"],
            "major_projects": ["Production Food Delivery Application with Live Location Tracking, Push Notifications, and Stripe Checkout"]
        },
        "interview_questions": [
            {"q": "What is the difference between FlatList and ScrollView in React Native?", "a": "ScrollView renders all child components at once regardless of whether they are on screen, consuming heavy memory. FlatList renders items lazily as they scroll into view (virtualization), optimizing memory for long lists."},
            {"q": "What advantages does the New Architecture (JSI/Fabric) bring to React Native?", "a": "The JavaScript Interface (JSI) eliminates the asynchronous JSON bridge, allowing JavaScript to directly hold references to C++ native host objects with zero serialization overhead."}
        ],
        "learning_resources": ["React Native Official Documentation (reactnative.dev)", "Expo Documentation (docs.expo.dev)", "Fullstack React Native Course"]
    },
    "vue": {
        "id": "vue",
        "name": "Vue.js",
        "category": "Web Development",
        "intro": "Progressive, approachable JavaScript framework for building user interfaces with an intuitive template syntax and reactive state system.",
        "definition": "Vue.js is an open-source model-view-viewmodel front-end JavaScript framework that features fine-grained reactivity and single-file components (SFCs).",
        "prerequisites": ["HTML", "CSS", "JavaScript (ES6+)"],
        "learning_time": "6-8 weeks",
        "related_skills": ["Pinia", "Vue Router", "Vite", "TypeScript", "Tailwind CSS"],
        "next_steps": ["Learn Nuxt.js for SSR", "Master Pinia state management", "Build full-stack apps with Vue and Flask/Node"],
        "beginner": {
            "topics": ["Vue 3 fundamentals and Single File Components (.vue)", "Template syntax, text interpolation, and directives (v-if, v-for, v-model, v-bind, v-on)", "Reactive state with ref() and reactive()", "Computed properties and watchers", "Event handling and methods"],
            "syntax_guide": "Single File Components combine <template>, <script setup>, and <style scoped> in a single file. Two-way data binding uses v-model.",
            "code_example": (
                "<script setup>\n"
                "import { ref, computed } from 'vue';\n\n"
                "const count = ref(0);\n"
                "const isEven = computed(() => count.value % 2 === 0);\n\n"
                "function increment() {\n"
                "  count.value++;\n"
                "}\n"
                "</script>\n\n"
                "<template>\n"
                "  <div class=\"counter\">\n"
                "    <p>Count: {{ count }} ({{ isEven ? 'Even' : 'Odd' }})</p>\n"
                "    <button @click=\"increment\">+ Increment</button>\n"
                "  </div>\n"
                "</template>"
            ),
            "expected_output": "Interactive reactive button that increments count and dynamically updates 'Even'/'Odd'.",
            "exercises": [
                "Build a reactive to-do app with add, delete, and mark-completed functionalities in Vue 3.",
                "Create a real-time character counter for a textarea that turns red when exceeding 280 characters."
            ]
        },
        "intermediate": {
            "topics": ["Vue Router for single-page routing", "Pinia for centralized state management", "Component communication: Props, Emits, and Provide/Inject", "Composables (reusable stateful logic)", "Lifecycle hooks: onMounted, onUpdated, onUnmounted"],
            "assignments": ["Build a dynamic product dashboard with category filters, sort options, and Pinia cart state."],
            "mini_projects": ["Recipe Discovery Web App", "Kanban Task Board with Drag & Drop"]
        },
        "advanced": {
            "topics": ["Nuxt 3 for Server-Side Rendering (SSR) and Static Site Generation (SSG)", "Custom directives and Vue plugins", "TypeScript integration in Vue 3", "Performance optimization and virtual list rendering"],
            "major_projects": ["Enterprise SaaS Analytics Portal with Nuxt 3, Pinia, Tailwind CSS, and Chart.js"]
        },
        "interview_questions": [
            {"q": "What is the difference between ref() and reactive() in Vue 3?", "a": "ref() takes any value (primitives or objects) and wraps it in a reactive object accessible via .value. reactive() only takes objects/collections and returns a reactive Proxy without requiring .value."},
            {"q": "How does Vue's reactivity system work in Vue 3 compared to Vue 2?", "a": "Vue 2 used Object.defineProperty, which couldn't detect new property additions or array index modifications. Vue 3 uses ES6 Proxy, which transparently intercepts all property reads and writes."}
        ],
        "learning_resources": ["Vue.js Official Documentation (vuejs.org)", "Vue Mastery Course", "Vue School Tutorials"]
    },
    "angular": {
        "id": "angular",
        "name": "Angular",
        "category": "Web Development",
        "intro": "Enterprise-grade web framework developed by Google for building scalable single-page web applications with TypeScript.",
        "definition": "Angular is a platform and framework for building single-page client applications using TypeScript, dependency injection, and component-based architecture.",
        "prerequisites": ["HTML", "CSS", "Strong TypeScript fundamentals"],
        "learning_time": "8-12 weeks",
        "related_skills": ["TypeScript", "RxJS", "NgRx", "REST APIs", "Karma/Jasmine"],
        "next_steps": ["Master RxJS operators", "Learn NgRx for enterprise state", "Explore Angular Signals"],
        "beginner": {
            "topics": ["Angular CLI and workspace architecture", "Components, templates, and data binding (interpolation, property, event, two-way)", "Directives: *ngIf, *ngFor, and modern control flow (@if, @for)", "Services and Dependency Injection", "Pipes for data transformation"],
            "syntax_guide": "Angular uses decorators like @Component and @Injectable. Standalone components simplify imports without requiring NgModules.",
            "code_example": (
                "import { Component } from '@angular/core';\n\n"
                "@Component({\n"
                "  selector: 'app-greeting',\n"
                "  standalone: true,\n"
                "  template: `\n"
                "    <div class=\"greeting\">\n"
                "      <h2>Welcome, {{ username }}!</h2>\n"
                "      <button (click)=\"toggleRole()\">Toggle Role ({{ role }})</button>\n"
                "    </div>\n"
                "  `\n"
                "})\n"
                "export class GreetingComponent {\n"
                "  username = 'Learner';\n"
                "  role = 'Student';\n"
                "  toggleRole() { this.role = this.role === 'Student' ? 'Engineer' : 'Student'; }\n"
                "}"
            ),
            "expected_output": "Renders greeting component with dynamic role toggling upon button click.",
            "exercises": [
                "Build an Angular task list component that uses @for and @if to render and filter active tasks.",
                "Create an Angular service that fetches user records from an API and injects it into a list component."
            ]
        },
        "intermediate": {
            "topics": ["Reactive Forms with custom validators", "RxJS Observables, Subjects, and common operators (map, filter, switchMap, debounceTime)", "Angular Routing, Route Guards (CanActivate), and lazy-loaded routes", "HTTP Client and HTTP Interceptors for JWT auth"],
            "assignments": ["Build a multi-step employee registration reactive form with custom email uniqueness validation and JWT interceptor."],
            "mini_projects": ["Weather Dashboard with RxJS switchMap", "Contact Book with Reactive Forms"]
        },
        "advanced": {
            "topics": ["Angular Signals for fine-grained reactivity", "State management with NgRx (Actions, Reducers, Effects, Selectors)", "Angular Universal / SSR for performance and SEO", "Micro-frontend architecture with Module Federation"],
            "major_projects": ["Enterprise Banking Dashboard with NgRx, Reactive Forms, Role Guards, and Highcharts"]
        },
        "interview_questions": [
            {"q": "What is the difference between Promises and Observables in Angular?", "a": "Promises handle a single asynchronous event and cannot be cancelled. Observables (RxJS) handle streams of zero or multiple events over time, can be cancelled (unsubscribed), and offer powerful operators like map, filter, and switchMap."},
            {"q": "What are Angular Signals and how do they improve on Zone.js?", "a": "Signals provide fine-grained, synchronous reactivity that tracks dependencies directly. They enable targeted DOM updates without requiring Zone.js to monkey-patch asynchronous browser APIs for change detection."}
        ],
        "learning_resources": ["Angular Official Docs (angular.dev)", "Ultimate Angular Courses by Todd Motto", "RxJS Documentation"]
    },
    "django": {
        "id": "django",
        "name": "Django Web Framework",
        "category": "Web Development",
        "intro": "High-level Python web framework that encourages rapid development and clean, pragmatic design with batteries included.",
        "definition": "Django is a Python-based Model-Template-View (MTV) framework providing built-in ORM, administrative interface, user authentication, and CSRF protection.",
        "prerequisites": ["Python intermediate proficiency", "Basic SQL and HTML"],
        "learning_time": "8-10 weeks",
        "related_skills": ["Python", "Django REST Framework (DRF)", "PostgreSQL", "Celery", "Docker"],
        "next_steps": ["Master Django REST Framework (DRF)", "Set up Celery background queues", "Deploy with Gunicorn and Nginx"],
        "beginner": {
            "topics": ["Django project and app architecture", "MTV (Model-Template-View) pattern", "Django ORM: models, fields, and migrations", "Views, URL routing, and templates", "The Django Admin dashboard"],
            "syntax_guide": "Models define database tables as Python classes. Run 'python manage.py makemigrations' and 'migrate' to sync schema changes.",
            "code_example": (
                "from django.db import models\n\n"
                "class Course(models.Model):\n"
                "    title = models.CharField(max_length=200)\n"
                "    category = models.CharField(max_length=100)\n"
                "    duration_weeks = models.IntegerField(default=8)\n"
                "    is_published = models.BooleanField(default=True)\n\n"
                "    def __str__(self):\n"
                "        return f\"{self.title} ({self.category})\""
            ),
            "expected_output": "Defines a database-backed Course model with automatic admin interface support.",
            "exercises": [
                "Create a Blog app in Django with Post and Comment models and register them in the Admin.",
                "Write a Django view that queries all published courses and renders them in an HTML template."
            ]
        },
        "intermediate": {
            "topics": ["Django REST Framework (DRF): Serializers, APIView, ViewSets, and Routers", "User authentication, permissions, and Token/JWT auth in DRF", "Form processing, validation, and CSRF protection", "Database optimization: select_related and prefetch_related to eliminate N+1 queries"],
            "assignments": ["Build a complete REST API for an online course marketplace with student enrollment using DRF and PostgreSQL."],
            "mini_projects": ["Job Board with Search & Filters", "User Auth API with JWT and Refresh Tokens"]
        },
        "advanced": {
            "topics": ["Async background tasks with Celery and Redis", "Django Channels for WebSockets and real-time chat", "Custom middleware, signals, and security hardening", "Production deployment with Docker, Gunicorn, Nginx, and AWS S3"],
            "major_projects": ["Production B2B SaaS Learning Management Platform with Stripe Subscriptions, Celery Reports, and DRF"]
        },
        "interview_questions": [
            {"q": "What is the difference between select_related and prefetch_related in Django ORM?", "a": "select_related performs an SQL JOIN in a single query for single-valued relationships (ForeignKey, OneToOne). prefetch_related executes a separate query for multi-valued relationships (ManyToMany, reverse ForeignKey) and joins them in Python."},
            {"q": "How does Django protect against CSRF attacks?", "a": "Django generates a unique CSRF token stored in a user cookie and validates that form POST requests include this token via the CsrfViewMiddleware."}
        ],
        "learning_resources": ["Django Official Docs (djangoproject.com)", "Django for Beginners by William S. Vincent", "Django REST Framework Documentation"]
    },
    "flask": {
        "id": "flask",
        "name": "Flask & API Development",
        "category": "Web Development",
        "intro": "Lightweight WSGI Python microframework designed for fast, modular web and REST API development (powers the Carrevo backend!).",
        "definition": "Flask is a lightweight, extensible micro web framework for Python based on Werkzeug and Jinja2, offering freedom of architecture without rigid boilerplates.",
        "prerequisites": ["Python fundamentals"],
        "learning_time": "4-6 weeks",
        "related_skills": ["Python", "PostgreSQL", "SQLAlchemy", "JWT Auth", "Docker"],
        "next_steps": ["Master SQLAlchemy ORM", "Implement JWT authentication", "Deploy to cloud with Gunicorn and Nginx"],
        "beginner": {
            "topics": ["Flask application structure and app.run()", "Route decorators (@app.route) and HTTP methods (GET, POST, PUT, DELETE)", "Request object: request.get_json(), query parameters, and form data", "Returning JSON responses with jsonify() and status codes", "Jinja2 template rendering"],
            "syntax_guide": "Use @app.route('/path', methods=['GET', 'POST']) to bind URLs to controller functions. Return tuples like (jsonify(data), 200).",
            "code_example": (
                "from flask import Flask, jsonify, request\n\n"
                "app = Flask(__name__)\n\n"
                "@app.route('/api/health', methods=['GET'])\n"
                "def health():\n"
                "    return jsonify({'status': 'ok', 'service': 'Carrevo API'}), 200\n\n"
                "if __name__ == '__main__':\n"
                "    app.run(port=5000)"
            ),
            "expected_output": "Starts Flask server responding on http://127.0.0.1:5000/api/health with status 200.",
            "exercises": [
                "Build a Flask endpoint that accepts JSON with {name, age} and returns a greeting with eligibility status.",
                "Create a Flask route that handles 404 errors with a custom JSON error payload."
            ]
        },
        "intermediate": {
            "topics": ["Flask Blueprints for modular project organization", "Database integration with SQLAlchemy and Alembic migrations", "Authentication with PyJWT and custom @token_required decorators", "Error handling with @app.errorhandler and Flask-Limiter for rate limiting"],
            "assignments": ["Build a complete notes REST API with user registration, login, JWT protection, and SQLite/PostgreSQL storage."],
            "mini_projects": ["Book Review REST API with JWT Auth", "URL Shortener Microservice"]
        },
        "advanced": {
            "topics": ["Application Factory pattern and test client with Pytest", "Background workers with Celery and Redis", "Asynchronous endpoints in Flask 2.0+", "Production containerization with multi-stage Dockerfile and Gunicorn WSGI"],
            "major_projects": ["Production Full-Stack Guidance Platform backend with PostgreSQL, NLP Classifier, and JWT Authentication (like Carrevo!)"]
        },
        "interview_questions": [
            {"q": "What is the difference between Flask and Django?", "a": "Django is a full-featured 'batteries-included' framework with built-in ORM, admin, and auth. Flask is a lightweight microframework that provides core routing and HTTP handling, allowing developers to choose their own database, auth, and folder structure."},
            {"q": "How does Flask's application context and request context work?", "a": "Flask uses context locals (like g and request) powered by Werkzeug LocalProxy. The request context stores incoming HTTP data; the application context stores app-level resources like database connections and logger configs."}
        ],
        "learning_resources": ["Flask Documentation (flask.palletsprojects.com)", "Flask Web Development by Miguel Grinberg", "The Flask Mega-Tutorial"]
    },
    "mongodb": {
        "id": "mongodb",
        "name": "MongoDB & NoSQL Databases",
        "category": "Databases & Data Management",
        "intro": "The leading document-oriented NoSQL database designed for high availability, horizontal scalability, and developer agility with JSON-like BSON documents.",
        "definition": "MongoDB is a schema-flexible document database storing data in BSON format with rich indexing, aggregation pipelines, and distributed replica sets.",
        "prerequisites": ["Basic understanding of databases and JSON"],
        "learning_time": "4-6 weeks",
        "related_skills": ["Node.js", "Mongoose", "Express", "Python / PyMongo", "NoSQL"],
        "next_steps": ["Master MongoDB Aggregation Pipeline", "Learn Mongoose ODM in Node.js", "Implement database sharding and replica sets"],
        "beginner": {
            "topics": ["NoSQL vs Relational databases: Documents & Collections vs Tables & Rows", "CRUD operations: insertOne/insertMany, find, updateOne/updateMany, deleteOne", "Query operators: $eq, $gt, $in, $and, $or", "Field projection and sorting (.sort(), .limit(), .skip())", "MongoDB Compass graphical interface and mongosh CLI"],
            "syntax_guide": "Data is stored as JSON-like documents. IDs are unique ObjectIds by default. Queries are expressed as JSON filter criteria.",
            "code_example": (
                "// mongosh command examples\n"
                "db.courses.insertOne({\n"
                "  title: 'Python for Beginners',\n"
                "  skills: ['python', 'basics', 'loops'],\n"
                "  rating: 4.8,\n"
                "  isPublished: true\n"
                "});\n\n"
                "// Find published courses with rating >= 4.5\n"
                "db.courses.find(\n"
                "  { isPublished: true, rating: { $gte: 4.5 } },\n"
                "  { title: 1, rating: 1, _id: 0 }\n"
                ");"
            ),
            "expected_output": "{ title: 'Python for Beginners', rating: 4.8 }",
            "exercises": [
                "Insert 5 student records with embedded course arrays and query for students enrolled in 'Python'.",
                "Write an update query using $set and $push to add a new skill to a user's skills array."
            ]
        },
        "intermediate": {
            "topics": ["The Aggregation Pipeline: $match, $group, $project, $lookup (joins), $unwind", "Index creation and performance tuning with explain('executionStats')", "Data modeling: Embedding vs Referencing documents", "Mongoose ODM in Node.js / Express or PyMongo in Python"],
            "assignments": ["Build an e-commerce order aggregation pipeline that calculates total revenue per product category and monthly sales trends."],
            "mini_projects": ["Product Catalog with Faceted Search", "Blog Platform with Comment Threading"]
        },
        "advanced": {
            "topics": ["High availability with Replica Sets and automatic failover", "Horizontal scaling with Sharded Clusters and shard key selection", "MongoDB Atlas cloud deployment, backup, and vector search (Atlas Vector Search)", "Transactions and ACID guarantees in multi-document operations"],
            "major_projects": ["Real-Time Analytics Data Store storing high-volume IoT telemetry with time-series collections and aggregation dashboards"]
        },
        "interview_questions": [
            {"q": "When should you embed documents versus referencing them in MongoDB?", "a": "Embed when data has a 1-to-1 or 1-to-few relationship and is frequently queried together (e.g. addresses of a user). Reference when data has 1-to-many or many-to-many relationships, when child documents grow unboundedly, or when data is queried independently."},
            {"q": "How does the Aggregation Pipeline work in MongoDB?", "a": "Documents pass through a multi-stage sequence (like Unix pipes) where each stage transforms the stream of documents ($match filters, $group aggregates, $sort orders, $project reshapes) before outputting results."}
        ],
        "learning_resources": ["MongoDB University (learn.mongodb.com)", "MongoDB: The Definitive Guide by Shannon Bradshaw", "Mongoose Documentation"]
    },
    "postgresql": {
        "id": "postgresql",
        "name": "PostgreSQL & Advanced Relational Databases",
        "category": "Databases & Data Management",
        "intro": "The world's most advanced open-source relational database, known for reliability, robust feature sets, and extensibility.",
        "definition": "PostgreSQL is an enterprise-grade object-relational database management system (ORDBMS) supporting advanced data types, ACID compliance, CTEs, and JSONB.",
        "prerequisites": ["Basic SQL queries (SELECT, INSERT, UPDATE, DELETE)"],
        "learning_time": "6-8 weeks",
        "related_skills": ["SQL", "pgvector", "Database Administration", "Python / psycopg2", "Docker"],
        "next_steps": ["Master query tuning with EXPLAIN ANALYZE", "Explore pgvector for AI applications", "Set up streaming replication and connection pooling with PgBouncer"],
        "beginner": {
            "topics": ["PostgreSQL installation, psql CLI, and pgAdmin", "Data types: SERIAL, UUID, VARCHAR, TEXT, TIMESTAMP, BOOLEAN, ARRAY, JSONB", "Primary keys, Foreign keys, and referential integrity constraints", "Complex joins: INNER, LEFT, RIGHT, FULL OUTER", "Transactions: BEGIN, COMMIT, ROLLBACK"],
            "syntax_guide": "PostgreSQL is standard SQL compliant. Use RETURNING clause to get inserted IDs. Single quotes for strings, double quotes for table/column identifiers.",
            "code_example": (
                "-- Create table with constraints and RETURNING\n"
                "CREATE TABLE IF NOT EXISTS users (\n"
                "    id SERIAL PRIMARY KEY,\n"
                "    username VARCHAR(50) UNIQUE NOT NULL,\n"
                "    email VARCHAR(100) UNIQUE NOT NULL,\n"
                "    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()\n"
                ");\n\n"
                "INSERT INTO users (username, email)\n"
                "VALUES ('carrevo_learner', 'learner@example.com')\n"
                "RETURNING id, username, created_at;"
            ),
            "expected_output": "Returns the generated id, username, and timestamp immediately after insert.",
            "exercises": [
                "Write a query using LEFT JOIN to find all users who have never sent a message in the conversations table.",
                "Create a table with a JSONB column and query for records matching a specific key inside the JSON."
            ]
        },
        "intermediate": {
            "topics": ["Common Table Expressions (WITH clauses / CTEs) and Recursive CTEs", "Window functions: ROW_NUMBER(), RANK(), DENSE_RANK(), LAG(), LEAD()", "JSONB indexing with GIN indexes and querying with ->> and ?", "Query optimization: EXPLAIN ANALYZE, B-Tree, and Hash indexes", "Full-Text Search with tsvector and tsquery"],
            "assignments": ["Build an audit logging trigger that automatically records all changes (old and new values) made to a sensitive accounts table."],
            "mini_projects": ["Leaderboard Service using Window Functions", "Document Tagging & Search Engine with JSONB & GIN Indexes"]
        },
        "advanced": {
            "topics": ["Vector similarity search with pgvector (Cosine & L2 distance for AI embeddings)", "Connection pooling with PgBouncer for handling 10,000+ connections", "Streaming replication, read replicas, and WAL archiving", "Partitioning large tables by date or hash for high throughput"],
            "major_projects": ["High-Availability Enterprise Database Cluster with Streaming Replication, pgvector AI Search, and Automated Backups"]
        },
        "interview_questions": [
            {"q": "What are Transaction Isolation Levels in PostgreSQL and which is default?", "a": "PostgreSQL supports Read Committed (default), Repeatable Read, and Serializable. Read Committed ensures queries see only data committed before the query began, preventing dirty reads."},
            {"q": "How does JSONB differ from regular JSON in PostgreSQL?", "a": "JSON stores exact raw text (requiring re-parsing on every read). JSONB stores decomposed binary data, which is slightly slower to write but much faster to query and supports GIN indexing for fast lookups."}
        ],
        "learning_resources": ["PostgreSQL Official Documentation (postgresql.org)", "The Art of PostgreSQL by Dimitri Fontaine", "Use The Index, Luke! Guide"]
    },
    "git": {
        "id": "git",
        "name": "Git & GitHub Version Control",
        "category": "Computer Science & Development Tools",
        "intro": "The industry-standard distributed version control system for tracking source code changes and collaborating across engineering teams.",
        "definition": "Git is a distributed version control system that records changes to files over time as snapshots, enabling branching, merging, and distributed collaboration.",
        "prerequisites": ["Basic command-line terminal usage"],
        "learning_time": "3-4 weeks",
        "related_skills": ["GitHub", "GitLab", "CI/CD", "Linux", "Team Collaboration"],
        "next_steps": ["Automate testing with GitHub Actions", "Master interactive rebase workflows", "Contribute to open-source repositories"],
        "beginner": {
            "topics": ["Version control concepts: Working directory, Staging area, Repository", "git init, git clone, git status, git add, and git commit", "git log and git diff for inspecting project history", "Creating and switching branches: git branch, git checkout, git switch", "Pushing and pulling to remote repositories (git remote, git push, git pull)"],
            "syntax_guide": "Always write clear imperative commit messages (e.g., 'Add user authentication endpoint' not 'added some stuff'). Use .gitignore to exclude secrets and build artifacts.",
            "code_example": (
                "# Initialize, stage, and commit\n"
                "git init\n"
                "git add .\n"
                "git commit -m \"feat: initialize Carrevo platform repository\"\n"
                "# Create and switch to a feature branch\n"
                "git checkout -b feature/auth-overhaul\n"
                "# Push branch to GitHub\n"
                "git push -u origin feature/auth-overhaul"
            ),
            "expected_output": "Creates new branch 'feature/auth-overhaul' and pushes commit upstream to GitHub.",
            "exercises": [
                "Initialize a git repository, commit 3 files, and roll back the last commit using git reset --soft HEAD~1.",
                "Simulate and resolve a merge conflict between two branches editing the same line of code."
            ]
        },
        "intermediate": {
            "topics": ["Merging vs Rebasing (git merge vs git rebase)", "Resolving merge conflicts like a pro", "git stash for saving uncommitted work temporarily", "git cherry-pick and git revert for targeted fixes", "Creating Pull Requests and conducting effective Code Reviews on GitHub"],
            "assignments": ["Configure a GitHub repository with branch protection rules, requiring 1 approved review and passing CI before merging to main."],
            "mini_projects": ["Collaborative Open-Source Contribution Workflow", "Automated Release Workflow with Semantic Versioning"]
        },
        "advanced": {
            "topics": ["Interactive rebase (git rebase -i) for squashing and cleaning history", "git bisect for binary-searching commits to find a regression bug", "Git hooks with pre-commit framework for automated linting and security checks", "GitHub Actions CI/CD workflows for automated testing and builds"],
            "major_projects": ["Complete Production CI/CD Pipeline on GitHub Actions with Automated Testing, Security Scans, and Multi-Stage Deployment"]
        },
        "interview_questions": [
            {"q": "What is the difference between git merge and git rebase?", "a": "git merge combines two branch histories with a merge commit, preserving exact chronological history. git rebase reapplies commits on top of another base branch, creating a clean linear project history without merge commits."},
            {"q": "What is the difference between git reset and git revert?", "a": "git reset moves the current branch pointer backward (rewriting history, dangerous on shared branches). git revert creates a brand-new commit that undoes the changes of an earlier commit, safely preserving history."}
        ],
        "learning_resources": ["Pro Git Book (free at git-scm.com/book)", "GitHub Skills Interactive Labs", "Learn Git Branching (learngitbranching.js.org)"]
    },
    "devops": {
        "id": "devops",
        "name": "DevOps, Docker & CI/CD",
        "category": "Computer Science & Infrastructure",
        "intro": "The modern practice of uniting software development and IT operations to deliver faster, reliable, automated software releases.",
        "definition": "DevOps is a set of cultural philosophies, practices, and tools that automate and integrate software development and infrastructure operations.",
        "prerequisites": ["Linux command line basics", "Git version control"],
        "learning_time": "8-12 weeks",
        "related_skills": ["Docker", "Kubernetes", "Linux", "CI/CD", "Terraform", "Cloud"],
        "next_steps": ["Learn Kubernetes container orchestration", "Master Infrastructure as Code with Terraform", "Implement production monitoring with Prometheus & Grafana"],
        "beginner": {
            "topics": ["DevOps lifecycle and philosophy (Plan, Code, Build, Test, Release, Deploy, Operate, Monitor)", "Docker architecture: Images, Containers, Registries, and Dockerfiles", "Core Docker commands: docker build, docker run, docker ps, docker stop, docker logs", "Docker Volumes for data persistence and Port Forwarding", "Docker Compose for running multi-container applications"],
            "syntax_guide": "Dockerfiles define instructions sequentially (FROM, WORKDIR, COPY, RUN, EXPOSE, CMD). Use multi-stage builds to keep production images small.",
            "code_example": (
                "# Production-grade multi-stage Dockerfile for Python/Flask\n"
                "FROM python:3.12-slim AS builder\n"
                "WORKDIR /app\n"
                "COPY requirements.txt .\n"
                "RUN pip install --no-cache-dir -r requirements.txt\n\n"
                "FROM python:3.12-slim\n"
                "WORKDIR /app\n"
                "COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages\n"
                "COPY . .\n"
                "EXPOSE 5000\n"
                "CMD [\"python\", \"app.py\"]"
            ),
            "expected_output": "Builds a lightweight ~120MB container ready to serve the Flask app anywhere.",
            "exercises": [
                "Write a Dockerfile for a Node.js or Python application and run it locally on port 8080.",
                "Create a docker-compose.yml file that launches both a web backend and a PostgreSQL database with persistent storage."
            ]
        },
        "intermediate": {
            "topics": ["Automated CI/CD pipelines with GitHub Actions", "Container image scanning with Trivy for vulnerabilities", "Nginx reverse proxy and SSL certificate automation with Let's Encrypt", "Linux systemd services for background process management", "Automated database migrations in deployment pipelines"],
            "assignments": ["Build a GitHub Actions workflow that automatically runs tests, builds a Docker image on main push, and pushes it to Docker Hub."],
            "mini_projects": ["Multi-Container Web Stack with Docker Compose", "Automated GitHub Actions CI/CD Pipeline"]
        },
        "advanced": {
            "topics": ["Kubernetes fundamentals: Pods, Deployments, Services, Ingress, and ConfigMaps", "Infrastructure as Code (IaC) with Terraform on AWS", "Zero-downtime deployment strategies (Blue/Green, Canary releases)", "Observability stack: Prometheus metrics, Grafana dashboards, and Loki log aggregation"],
            "major_projects": ["Enterprise Cloud Deployment Pipeline with Terraform, Kubernetes Autoscaling, and Grafana Observability Dashboard"]
        },
        "interview_questions": [
            {"q": "What is the difference between a Container and a Virtual Machine?", "a": "A Virtual Machine packages a full guest operating system on top of a hypervisor, consuming gigabytes of memory. A Container shares the host OS kernel and isolates processes using namespaces and cgroups, starting in milliseconds and consuming megabytes."},
            {"q": "What is Continuous Integration versus Continuous Delivery vs Continuous Deployment?", "a": "CI automatically builds and tests code on every commit. CD (Delivery) automatically prepares and stages tested code for manual production release. Continuous Deployment automatically deploys every passing build directly to production."}
        ],
        "learning_resources": ["Docker Deep Dive by Nigel Poulton", "The DevOps Handbook by Gene Kim", "DevOps Roadmap on roadmap.sh/devops"]
    },
    "cloud_computing": {
        "id": "cloud_computing",
        "name": "Cloud Computing (AWS, Azure & GCP)",
        "category": "Computer Science & Infrastructure",
        "intro": "On-demand delivery of computing power, database storage, applications, and IT resources over the internet with pay-as-you-go pricing.",
        "definition": "Cloud computing is the on-demand availability of computer system resources (especially data storage and compute power) without direct active management by the user.",
        "prerequisites": ["Basic networking and operating system concepts"],
        "learning_time": "8-12 weeks",
        "related_skills": ["AWS", "Azure", "Linux", "DevOps", "Terraform", "Docker"],
        "next_steps": ["Prepare for AWS Solutions Architect Associate or Azure AZ-104", "Build serverless applications with AWS Lambda", "Automate infrastructure with Terraform"],
        "beginner": {
            "topics": ["Cloud service models: IaaS (EC2), PaaS (Elastic Beanstalk / App Engine), SaaS (Google Workspace)", "Cloud deployment models: Public, Private, Hybrid, and Multi-cloud", "Core AWS services: EC2 (compute), S3 (object storage), VPC (networking), IAM (identity & access)", "High availability: Regions, Availability Zones (AZs), and Edge Locations", "Cloud pricing models and Free Tier usage"],
            "syntax_guide": "Use Identity and Access Management (IAM) to enforce least privilege. Never use the AWS root account for daily operations.",
            "code_example": (
                "# Uploading a file to AWS S3 using Python boto3 SDK\n"
                "import boto3\n\n"
                "s3 = boto3.client('s3')\n"
                "s3.upload_file(\n"
                "    Filename='carrevo_backup.sql',\n"
                "    Bucket='carrevo-production-backups',\n"
                "    Key='backups/2026/carrevo_backup.sql'\n"
                ")\n"
                "print(\"Backup successfully uploaded to AWS S3!\")"
            ),
            "expected_output": "Backup successfully uploaded to AWS S3!",
            "exercises": [
                "Launch a free-tier Ubuntu EC2 instance, configure security groups for port 80/22, and SSH into it.",
                "Create an S3 bucket, configure public read permissions for a static HTML file, and host a static webpage."
            ]
        },
        "intermediate": {
            "topics": ["Virtual Private Cloud (VPC): Subnets, Route Tables, Internet Gateways, NAT Gateways", "Relational Database Service (RDS) with automated backups and multi-AZ failover", "Application Load Balancer (ALB) and Auto Scaling Groups (ASG)", "Serverless computing with AWS Lambda and API Gateway"],
            "assignments": ["Deploy a high-availability web application across 2 availability zones behind an Application Load Balancer with auto-scaling."],
            "mini_projects": ["Serverless Contact Form API with AWS Lambda & SES", "Static Portfolio Site on S3 with CloudFront CDN and SSL"]
        },
        "advanced": {
            "topics": ["Infrastructure as Code with Terraform on AWS", "Cloud security governance: AWS Organizations, KMS encryption, GuardDuty", "Event-driven serverless architectures with EventBridge, SQS, and SNS", "Disaster recovery planning: Pilot Light, Warm Standby, and Multi-Region Active-Active"],
            "major_projects": ["Highly Available Multi-Tier Cloud Architecture with Auto-Scaling, Aurora Postgres, CloudFront CDN, and Terraform Provisioning"]
        },
        "interview_questions": [
            {"q": "Explain the AWS Shared Responsibility Model.", "a": "AWS is responsible for 'Security OF the Cloud' (hardware, physical data centers, host OS, virtualization). The customer is responsible for 'Security IN the Cloud' (guest OS patching, firewall rules, IAM access, encryption, and application data)."},
            {"q": "What is the difference between S3 Standard, S3 Infrequent Access, and S3 Glacier?", "a": "S3 Standard is for active, frequently accessed data with low latency. S3 Infrequent Access offers lower storage cost with a retrieval fee for data accessed less than once a month. S3 Glacier is for ultra-low-cost long-term archival with retrieval times from minutes to hours."}
        ],
        "learning_resources": ["AWS Certified Solutions Architect Official Study Guide", "A Cloud Guru / Pluralsight Cloud Courses", "AWS Skill Builder (free training)"]
    },
    "operating_systems": {
        "id": "operating_systems",
        "name": "Operating Systems & Linux Architecture",
        "category": "Computer Science & IT",
        "intro": "The fundamental software that manages computer hardware, system resources, memory, and processes, enabling all other software to run.",
        "definition": "An operating system is system software that manages computer hardware, software resources, and provides common services for computer programs.",
        "prerequisites": ["Basic computer fundamentals"],
        "learning_time": "6-8 weeks",
        "related_skills": ["Linux", "C", "Bash", "Computer Architecture", "Systems Programming"],
        "next_steps": ["Master Linux administration", "Learn systems programming in C or Rust", "Explore kernel internals"],
        "beginner": {
            "topics": ["Operating system roles and kernel vs user space architecture", "Processes vs Threads: Process Control Block (PCB) and context switching", "CPU scheduling algorithms: First-Come First-Served, Round Robin, Shortest Job First", "Linux directory structure (/etc, /var, /usr, /home, /bin)", "Core Linux commands: ls, grep, find, ps, kill, top, htop, chmod, chown"],
            "syntax_guide": "In Linux, everything is treated as a file. Permissions follow read (4), write (2), execute (1) octal format (e.g. 755).",
            "code_example": (
                "# Linux process management CLI commands\n"
                "# Check CPU and memory consumption\n"
                "ps aux --sort=-%mem | head -n 5\n"
                "# Find process listening on port 5000\n"
                "ss -tulpn | grep :5000\n"
                "# Send graceful termination signal (SIGTERM)\n"
                "kill -15 <PID>"
            ),
            "expected_output": "Lists top 5 memory-consuming processes and displays network socket listeners.",
            "exercises": [
                "Write a bash script that checks if a process is running and restarts it if it crashes.",
                "Calculate average waiting time for a set of 4 processes under Round Robin scheduling with time quantum 4."
            ]
        },
        "intermediate": {
            "topics": ["Memory management: Paging, Segmentation, and Virtual Memory", "Page replacement algorithms: FIFO, LRU (Least Recently Used), Optimal", "Inter-Process Communication (IPC): Pipes, Shared Memory, Message Queues, Sockets", "Concurrency, Race Conditions, Mutexes, and Semaphores", "The 4 conditions of Deadlock and deadlock prevention"],
            "assignments": ["Implement the Producer-Consumer problem in Python or C using threading Semaphores to demonstrate thread synchronization."],
            "mini_projects": ["Custom Command-Line Shell in C", "Automated Linux System Monitor Script in Bash"]
        },
        "advanced": {
            "topics": ["Linux Virtual File System (VFS) and Inodes", "Linux namespaces and cgroups (the foundations of Docker containers)", "System calls (syscalls) interception and profiling with strace and ltrace", "Kernel module creation and Linux device drivers basics"],
            "major_projects": ["Multi-Threaded Process Scheduler Simulator with Priority Inversion Avoidance in C/Python"]
        },
        "interview_questions": [
            {"q": "What is Virtual Memory and what is a Page Fault?", "a": "Virtual Memory abstracts physical RAM using disk space (swap) and page tables, giving each process a contiguous virtual address space. A Page Fault occurs when a program accesses a virtual page that is not currently loaded in physical RAM, prompting the OS to fetch it from disk."},
            {"q": "What are the four necessary conditions for a Deadlock to occur?", "a": "1. Mutual Exclusion (resources cannot be shared). 2. Hold and Wait (process holds resource while waiting for another). 3. No Preemption (resources cannot be forcibly taken). 4. Circular Wait (a closed chain of processes waiting for resources)."}
        ],
        "learning_resources": ["Operating System Concepts (The Dinosaur Book) by Silberschatz", "Operating Systems: Three Easy Pieces by Remzi Arpaci-Dusseau (free online)", "Modern Operating Systems by Andrew Tanenbaum"]
    },
    "computer_networks": {
        "id": "computer_networks",
        "name": "Computer Networks & Protocols",
        "category": "Computer Science & IT",
        "intro": "The hardware and software infrastructure that connects computers globally, transmitting packets, routing traffic, and enabling the web.",
        "definition": "Computer networks are interconnected computing devices that exchange data and share resources using communication protocols like TCP/IP and HTTP.",
        "prerequisites": ["Basic understanding of operating systems"],
        "learning_time": "6-8 weeks",
        "related_skills": ["Cybersecurity", "DevOps", "Backend Development", "Cloud", "Linux"],
        "next_steps": ["Analyze network traffic with Wireshark", "Study for CompTIA Network+ or CCNA", "Build network diagnostic tools"],
        "beginner": {
            "topics": ["The OSI 7-Layer Model vs the TCP/IP 4-Layer Model", "IP Addressing: IPv4 vs IPv6, Subnetting, and CIDR notation", "DNS (Domain Name System): Root servers, TLDs, A, CNAME, and MX records", "Transport Layer: TCP (reliable, connection-oriented) vs UDP (fast, connectionless)", "Application Layer: HTTP/1.1, HTTP/2, HTTP/3, and HTTPS"],
            "syntax_guide": "IPv4 consists of 4 octets (32 bits). Ports identify applications on a machine (e.g. 80 for HTTP, 443 for HTTPS, 22 for SSH, 5432 for Postgres).",
            "code_example": (
                "import socket\n\n"
                "# Simple TCP port scanner in Python\n"
                "target_host = '127.0.0.1'\n"
                "ports_to_check = [80, 443, 5000, 5432]\n\n"
                "for port in ports_to_check:\n"
                "    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:\n"
                "        s.settimeout(0.5)\n"
                "        result = s.connect_ex((target_host, port))\n"
                "        status = 'OPEN' if result == 0 else 'CLOSED'\n"
                "        print(f\"Port {port}: {status}\")"
            ),
            "expected_output": "Port 80: CLOSED\nPort 443: CLOSED\nPort 5000: OPEN\nPort 5432: OPEN",
            "exercises": [
                "Calculate the network address, broadcast address, and usable host range for 192.168.10.0/26.",
                "Use Wireshark to capture and inspect a standard HTTP GET request and examine header fields."
            ]
        },
        "intermediate": {
            "topics": ["TCP 3-Way Handshake (SYN, SYN-ACK, ACK) and 4-Way Teardown (FIN/ACK)", "Flow Control (Sliding Window) and Congestion Control (TCP Tahoe/Reno)", "Routing protocols: Distance Vector (RIP) vs Link State (OSPF) and BGP", "TLS/SSL Handshake, asymmetric vs symmetric encryption, and Certificate Authorities (CAs)", "NAT (Network Address Translation) and Port Forwarding"],
            "assignments": ["Capture a full SSL/TLS handshake with Wireshark and document the Cipher Suite negotiation and Certificate verification steps."],
            "mini_projects": ["Multi-Client Chat Server using TCP Sockets in Python", "Custom HTTP/1.1 Web Server from Raw Sockets"]
        },
        "advanced": {
            "topics": ["Software-Defined Networking (SDN) and Network Virtualization", "HTTP/2 multiplexing vs HTTP/3 QUIC protocol over UDP", "CDN architecture and Anycast routing for global latency reduction", "Network security: Firewalls, IDS/IPS, DDoS mitigation, and SYN Flood defenses"],
            "major_projects": ["Distributed Network Packet Sniffer & Anomaly Detection Engine with Scapy and Python"]
        },
        "interview_questions": [
            {"q": "What happens when you type https://www.google.com in your browser and press Enter?", "a": "1. Browser checks DNS cache (local, OS, router, recursive resolver) to resolve IP. 2. TCP 3-way handshake established on port 443. 3. TLS handshake negotiates encryption keys. 4. Browser sends HTTP GET request. 5. Server responds with HTML/CSS. 6. Browser parses DOM and renders page."},
            {"q": "What is the difference between TCP and UDP?", "a": "TCP is connection-oriented, guarantees delivery through acknowledgments, retransmits lost packets, and orders data (used for HTTP, email, files). UDP is connectionless, sends packets without delivery guarantees or retransmission, minimizing latency (used for live streaming, gaming, DNS, VoIP)."}
        ],
        "learning_resources": ["Computer Networking: A Top-Down Approach by Kurose & Ross", "TCP/IP Illustrated by W. Richard Stevens", "Network+ Certification All-in-One Exam Guide"]
    },
    "system_design": {
        "id": "system_design",
        "name": "System Design & Software Architecture",
        "category": "Computer Science & IT",
        "intro": "The engineering discipline of defining the architecture, components, modules, interfaces, and data for a scalable system to satisfy specified business requirements.",
        "definition": "System design is the process of designing the architecture, components, interfaces, and data of a system to meet scalability, reliability, and maintainability requirements.",
        "prerequisites": ["Backend development experience", "Databases and networking fundamentals"],
        "learning_time": "8-10 weeks",
        "related_skills": ["Microservices", "PostgreSQL", "Redis", "Kafka", "Cloud Architecture"],
        "next_steps": ["Practice real-world system design interviews (URL shortener, Twitter, Netflix)", "Study distributed consensus (Raft, Paxos)", "Design high-concurrency payment gateways"],
        "beginner": {
            "topics": ["Scalability fundamentals: Vertical scaling (scale up) vs Horizontal scaling (scale out)", "Load balancers: Layer 4 vs Layer 7, Round Robin, Least Connections, and IP Hash", "Caching strategies: Cache-Aside, Write-Through, Write-Behind, and eviction policies (LRU, LFU)", "Database scaling: Read Replicas, Sharding (partitioning), and Federation", "The CAP Theorem: Consistency, Availability, Partition Tolerance"],
            "syntax_guide": "System design starts with clarifying requirements: Functional requirements (what the system does) and Non-functional requirements (throughput, latency, availability, durability).",
            "code_example": (
                "# Cache-Aside (Lazy Loading) pattern in Python with Redis\n"
                "import redis, json\n\n"
                "r = redis.Redis(host='localhost', port=6379, db=0)\n\n"
                "def get_user_profile(user_id):\n"
                "    cache_key = f\"user:{user_id}\"\n"
                "    # 1. Check cache\n"
                "    cached = r.get(cache_key)\n"
                "    if cached:\n"
                "        return json.loads(cached)  # Cache HIT\n"
                "    \n"
                "    # 2. Cache MISS: query database\n"
                "    user = db_query(\"SELECT * FROM users WHERE id = %s\", (user_id,))\n"
                "    # 3. Write to cache with 1-hour expiration\n"
                "    r.setex(cache_key, 3600, json.dumps(user))\n"
                "    return user"
            ),
            "expected_output": "Fast sub-millisecond profile lookups from memory on cache hits, falling back to database only on misses.",
            "exercises": [
                "Calculate the daily storage requirements for a photo-sharing app with 10M daily active users uploading 2 photos of 2MB each.",
                "Draw an architecture diagram for an URL Shortener (TinyURL) handling 1,000 write QPS and 10,000 read QPS."
            ]
        },
        "intermediate": {
            "topics": ["Message queues & event-driven architecture (RabbitMQ, Apache Kafka, AWS SQS)", "Consistent Hashing for distributed caching and database sharding", "Rate Limiting algorithms: Token Bucket, Leaky Bucket, Sliding Window Log", "Database replication models: Single-Leader, Multi-Leader, Leaderless (Dynamo-style)"],
            "assignments": ["Design a scalable Notification System that delivers push, email, and SMS notifications to 50M users with rate limiting and deduplication."],
            "mini_projects": ["Design TinyURL / URL Shortener Service", "Design Rate Limiter Middleware with Redis Token Bucket"]
        },
        "advanced": {
            "topics": ["Distributed transactions: 2-Phase Commit (2PC) vs Saga Pattern (Orchestration & Choreography)", "Distributed unique ID generation (Twitter Snowflake algorithm)", "CQRS (Command Query Responsibility Segregation) and Event Sourcing", "Designing High-Availability Systems: Netflix Video Streaming, Uber Ride Matching, WhatsApp Real-Time Chat"],
            "major_projects": ["Complete Architectural Blueprint and Benchmark Implementation of a Distributed E-Commerce Checkout System handling 100k peak QPS"]
        },
        "interview_questions": [
            {"q": "What is the CAP Theorem and why can't a distributed system have all three?", "a": "In the presence of a network partition (P), a distributed system must choose between Consistency (C - every read receives the most recent write or an error) and Availability (A - every request receives a non-error response without guarantee of latest write). Network partitions are unavoidable, so systems must choose CP or AP."},
            {"q": "How does Consistent Hashing solve the re-sharding problem in distributed caches?", "a": "Traditional hashing (key % N) remaps almost all keys when a server is added or removed. Consistent Hashing maps both servers and keys onto a circular ring (hash ring). Adding or removing a server only relocates keys belonging to the immediate neighboring server (k/N keys on average)."}
        ],
        "learning_resources": ["Designing Data-Intensive Applications (DDIA) by Martin Kleppmann", "System Design Interview by Alex Xu (Volume 1 & 2)", "System Design Primer on GitHub (donnemartin)"]
    },
    "deep_learning": {
        "id": "deep_learning",
        "name": "Deep Learning & Neural Networks",
        "category": "Artificial Intelligence & Data Science",
        "intro": "The subset of machine learning inspired by the biological brain that uses deep multi-layer neural networks to learn representations from unstructured data.",
        "definition": "Deep learning is a class of machine learning algorithms that uses multiple layers of nonlinear processing units to extract progressive higher-level features from raw data.",
        "prerequisites": ["Python proficiency", "Linear algebra and calculus basics", "Machine Learning fundamentals"],
        "learning_time": "10-14 weeks",
        "related_skills": ["PyTorch", "TensorFlow", "Computer Vision", "NLP", "Generative AI"],
        "next_steps": ["Build Computer Vision models with Vision Transformers", "Train Generative Adversarial Networks (GANs)", "Fine-tune Large Language Models"],
        "beginner": {
            "topics": ["Biological neurons vs Artificial Perceptrons", "Activation functions: Sigmoid, Tanh, ReLU, Leaky ReLU, Softmax", "Feedforward Neural Networks (MLPs) architecture", "Forward propagation, Loss functions (MSE, Cross-Entropy), and Backpropagation", "Gradient Descent optimizers: SGD, Momentum, RMSprop, Adam"],
            "syntax_guide": "PyTorch tensors are multidimensional arrays supporting GPU acceleration. Define models by subclassing torch.nn.Module and overriding forward().",
            "code_example": (
                "import torch\n"
                "import torch.nn as nn\n\n"
                "class SimpleMLP(nn.Module):\n"
                "    def __init__(self, in_features, hidden, out_features):\n"
                "        super().__init__()\n"
                "        self.net = nn.Sequential(\n"
                "            nn.Linear(in_features, hidden),\n"
                "            nn.ReLU(),\n"
                "            nn.Linear(hidden, out_features)\n"
                "        )\n\n"
                "    def forward(self, x):\n"
                "        return self.net(x)\n\n"
                "model = SimpleMLP(in_features=10, hidden=32, out_features=2)\n"
                "dummy_input = torch.randn(4, 10)  # batch of 4\n"
                "output = model(dummy_input)\n"
                "print(\"Output shape:\", output.shape)"
            ),
            "expected_output": "Output shape: torch.Size([4, 2])",
            "exercises": [
                "Implement a 3-layer neural network in PyTorch to classify handwritten digits from the MNIST dataset.",
                "Compare the training loss convergence between standard SGD and Adam optimizer on a synthetic dataset."
            ]
        },
        "intermediate": {
            "topics": ["Convolutional Neural Networks (CNNs): Convolutions, kernels, padding, stride, and pooling", "Computer Vision architectures: LeNet, AlexNet, VGG, ResNet (Residual connections)", "Regularization techniques: Dropout, Batch Normalization, Weight Decay (L2)", "Recurrent Neural Networks (RNNs), LSTMs, and GRUs for sequential time-series data"],
            "assignments": ["Build an image classifier for CIFAR-10 achieving >85% accuracy using ResNet-18 with transfer learning in PyTorch."],
            "mini_projects": ["Cat vs Dog Image Classifier with Transfer Learning", "Stock Price Time-Series Forecaster with LSTM"]
        },
        "advanced": {
            "topics": ["The Transformer architecture: Scaled Dot-Product Attention, Multi-Head Attention, Positional Encoding", "Generative Adversarial Networks (GANs) and Diffusion Models", "Self-supervised learning and contrastive learning (SimCLR)", "Model quantisation (INT8/FP16), pruning, and ONNX export for edge deployment"],
            "major_projects": ["Production End-to-End Medical Imaging Diagnostic App with ResNet Backbone and Explainability via Grad-CAM"]
        },
        "interview_questions": [
            {"q": "Why is the ReLU activation function preferred over Sigmoid in deep hidden layers?", "a": "Sigmoid suffers from vanishing gradients: for large positive or negative inputs, its derivative approaches zero, halting weight updates in deep networks. ReLU has a constant gradient of 1 for all positive inputs, preventing gradient vanishing and computing much faster."},
            {"q": "How do Residual Connections (skip connections) in ResNet solve the degradation problem in deep networks?", "a": "Skip connections allow the network to learn residual mappings F(x) = H(x) - x rather than the unreferenced mapping H(x). If a layer is unnecessary, the weights can easily shrink to zero, letting gradients flow directly backward through identity shortcuts."}
        ],
        "learning_resources": ["Deep Learning by Ian Goodfellow, Yoshua Bengio, and Aaron Courville", "Deep Learning with PyTorch by Eli Stevens", "Fast.ai Practical Deep Learning for Coders"]
    },
    "excel": {
        "id": "excel",
        "name": "Microsoft Excel & Advanced Analytics",
        "category": "Data & Productivity Tools",
        "intro": "The world's most widely used spreadsheet application for business reporting, data modeling, financial analysis, and decision support.",
        "definition": "Microsoft Excel is a spreadsheet program featuring calculation tools, graphing, pivot tables, and a macro programming language (VBA/Office Scripts).",
        "prerequisites": ["Basic computer literacy"],
        "learning_time": "4-6 weeks",
        "related_skills": ["Power BI", "SQL", "Data Analytics", "Financial Modeling"],
        "next_steps": ["Learn Power Query for automated ETL", "Transition to Power BI dashboards", "Master Python for Excel"],
        "beginner": {
            "topics": ["Worksheet navigation, cell references (relative vs absolute references with $)", "Basic mathematical functions: SUM, AVERAGE, COUNT, MIN, MAX", "Text manipulation: CONCATENATE, TEXTJOIN, LEFT, RIGHT, TRIM, PROPER", "Conditional formatting and data validation drop-down lists", "Sorting and multi-level filtering"],
            "syntax_guide": "Formulas always start with an equals sign (=). Use $A$1 for absolute referencing when copying formulas across rows or columns.",
            "code_example": (
                "-- Excel Formula Examples:\n"
                "=SUM(B2:B50)                        -- Total revenue\n"
                "=AVERAGE(C2:C50)                    -- Average order value\n"
                "=IF(D2>=1000, \"VIP\", \"Standard\")   -- Conditional tier\n"
                "=XLOOKUP(E2, Users!A:A, Users!C:C)  -- Modern exact lookup"
            ),
            "expected_output": "Dynamic calculation cells returning totals, averages, customer tiers, and exact lookups.",
            "exercises": [
                "Build a monthly personal expense tracker that calculates category totals and flags expenses over $500 in red.",
                "Use VLOOKUP or XLOOKUP to populate employee departments based on Employee IDs from another sheet."
            ]
        },
        "intermediate": {
            "topics": ["Modern lookup functions: XLOOKUP, INDEX & MATCH (replacing legacy VLOOKUP)", "Pivot Tables: Slicers, Timelines, Calculated Fields, and Summary Metrics", "Logical and financial functions: IFS, COUNTIF, SUMIFS, PMT, NPV, IRR", "Dynamic array formulas: UNIQUE, FILTER, SORT, SEQUENCE"],
            "assignments": ["Build a dynamic Sales Executive Dashboard using Pivot Tables, Slicers, and interactive Pivot Charts."],
            "mini_projects": ["Automated Payroll Calculation Model", "Dynamic Inventory Reorder Dashboard"]
        },
        "advanced": {
            "topics": ["Power Query (M language) for automated data extraction, transformation, and loading (ETL)", "Power Pivot and data modeling with 1-to-many relationships", "Basic DAX measures (CALCULATE, RELATED, SUMX) in Excel", "Scenario Manager, Goal Seek, and Solver for financial optimization"],
            "major_projects": ["Enterprise Multi-Year Financial Forecasting & Budgeting Model with Automated Power Query Imports and Sensitivity Analysis"]
        },
        "interview_questions": [
            {"q": "Why is XLOOKUP superior to traditional VLOOKUP in Excel?", "a": "XLOOKUP defaults to exact match (no FALSE required), can look up values to the left (unlike VLOOKUP), handles horizontal and vertical arrays, does not break when columns are inserted, and provides a built-in 'if_not_found' error handler."},
            {"q": "What is the difference between Power Query and a standard Pivot Table?", "a": "A Pivot Table summarizes data already loaded in the sheet. Power Query is an ETL engine that extracts data from external sources (databases, CSVs, APIs), cleans/transforms the data, and loads it into the data model automatically."}
        ],
        "learning_resources": ["Microsoft Learn Excel Training", "Excel Is Fun YouTube Channel by Mike Girvin", "Ctrl+Shift+Enter: Mastering Excel Array Formulas"]
    },
    "power_bi": {
        "id": "power_bi",
        "name": "Power BI & Business Intelligence",
        "category": "Data & Analytics",
        "intro": "Microsoft's market-leading business analytics service that connects disparate data sources into coherent, interactive, and visually immersive insights.",
        "definition": "Power BI is a suite of business analytics tools to analyze data and share insights through interactive dashboards, reports, and DAX calculations.",
        "prerequisites": ["Basic Excel knowledge", "Understanding of tabular data"],
        "learning_time": "6-8 weeks",
        "related_skills": ["SQL", "DAX", "Data Modeling", "Excel", "Tableau"],
        "next_steps": ["Master advanced DAX patterns", "Prepare for Microsoft PL-300 Certification", "Integrate Power BI with Azure Synapse / Databricks"],
        "beginner": {
            "topics": ["Power BI Desktop interface: Report, Data, and Model views", "Importing data from Excel, CSV, and SQL databases", "Power Query Editor: Cleaning, transforming, merging, and appending queries", "Core visual types: Bar charts, Line charts, Cards, Donut charts, and Tables", "Publishing reports to Power BI Service"],
            "syntax_guide": "Always build a Star Schema in the data model (Fact tables in center connected to Dimension tables via 1-to-many relationships).",
            "code_example": (
                "-- Basic DAX Measure Examples:\n"
                "Total Sales = SUM(FactSales[Revenue])\n\n"
                "Total Profit = SUM(FactSales[Revenue]) - SUM(FactSales[Cost])\n\n"
                "Profit Margin = DIVIDE([Total Profit], [Total Sales], 0)"
            ),
            "expected_output": "Calculates dynamic measures that automatically respond to dashboard slicers and filters.",
            "exercises": [
                "Import a retail sales CSV into Power BI, clean missing values in Power Query, and build a 3-visual report.",
                "Create a card visual showing Total Revenue with a slicer to filter by year and product category."
            ]
        },
        "intermediate": {
            "topics": ["Data modeling: Star Schema vs Snowflake Schema and relationship cardinality", "DAX basics: Calculated Columns vs Measures", "The CALCULATE function and filter context manipulation", "Time Intelligence functions: YTD, MTD, SAMEPERIODLASTYEAR, DATEADD", "Interactive report features: Drill-through, Bookmarks, and Tooltips"],
            "assignments": ["Build a Year-over-Year (YoY) Financial Performance Dashboard comparing current sales against SAMEPERIODLASTYEAR."],
            "mini_projects": ["Executive Sales Dashboard", "HR Employee Attrition & Diversity Report"]
        },
        "advanced": {
            "topics": ["Advanced DAX: Virtual tables (SUMX, AVERAGEX), ALL, ALLEXCEPT, USERELATIONSHIP", "Row-Level Security (RLS) for data privacy enforcement by department/region", "Incremental refresh for multi-million row datasets", "Power BI Service administration: Workspaces, Gateways, and Scheduled Refresh"],
            "major_projects": ["Enterprise Global Supply Chain & Inventory Optimization Dashboard with RLS, Incremental Refresh, and Mobile Layout"]
        },
        "interview_questions": [
            {"q": "What is the difference between a Calculated Column and a Measure in DAX?", "a": "A Calculated Column evaluates row-by-row during data refresh, consumes RAM storage in the model, and has row context. A Measure evaluates dynamically at query time based on user slicers and filters (filter context) and consumes no RAM storage."},
            {"q": "What does the CALCULATE function do in DAX?", "a": "CALCULATE evaluates an expression in a modified filter context. It is the only DAX function capable of overriding, adding, or removing filters from the current evaluation context."}
        ],
        "learning_resources": ["The Definitive Guide to DAX by Alberto Ferrari & Marco Russo (SQLBI)", "Microsoft PL-300 Certification Exam Path", "Guy in a Cube YouTube Channel"]
    },
    "statistics": {
        "id": "statistics",
        "name": "Statistics & Probability for Tech",
        "category": "Academic & Data Science",
        "intro": "The mathematical foundation of data science, machine learning, A/B testing, decision making, and quantitative research.",
        "definition": "Statistics is the mathematical science concerning the collection, organization, analysis, interpretation, and presentation of empirical data.",
        "prerequisites": ["Basic high-school algebra"],
        "learning_time": "6-8 weeks",
        "related_skills": ["Data Science", "Machine Learning", "Python", "A/B Testing", "R"],
        "next_steps": ["Apply statistics to A/B testing experiment design", "Learn Bayesian statistics", "Master Machine Learning mathematical foundations"],
        "beginner": {
            "topics": ["Descriptive statistics: Mean, Median, Mode, Variance, and Standard Deviation", "Measures of shape: Skewness and Kurtosis", "Data distributions: Normal (Gaussian), Uniform, and Binomial distributions", "Probability basics: Independent events, Conditional probability, and Bayes' Theorem", "Percentiles, Quartiles, and Interquartile Range (IQR) for outlier detection"],
            "syntax_guide": "Use standard deviation (Ïƒ) to measure spread around the mean (Î¼). The 68-95-99.7 rule applies to any normal distribution.",
            "code_example": (
                "import numpy as np\n"
                "from scipy import stats\n\n"
                "data = np.array([22, 25, 27, 29, 31, 35, 40, 42, 95])  # Note outlier 95\n"
                "mean = np.mean(data)\n"
                "median = np.median(data)\n"
                "std_dev = np.std(data)\n"
                "print(f\"Mean: {mean:.1f}, Median: {median:.1f}, Std Dev: {std_dev:.1f}\")"
            ),
            "expected_output": "Mean: 38.4, Median: 31.0, Std Dev: 20.8 (demonstrating why median is robust against outliers)",
            "exercises": [
                "Calculate the mean, median, and IQR for a dataset and use the 1.5*IQR rule to detect any outliers.",
                "Calculate the probability of drawing 2 aces in a row from a standard 52-card deck without replacement."
            ]
        },
        "intermediate": {
            "topics": ["The Central Limit Theorem (CLT) and sampling distributions", "Hypothesis testing framework: Null (H0) vs Alternative (H1) hypotheses, Type I and Type II errors", "Statistical tests: One-sample & Two-sample t-tests, Z-tests, and Chi-Square tests", "p-values, Significance level (alpha = 0.05), and Confidence Intervals", "Correlation vs Causation: Pearson and Spearman correlation coefficients"],
            "assignments": ["Conduct a two-sample independent t-test on an A/B test conversion dataset and determine if the variant is statistically significantly superior."],
            "mini_projects": ["A/B Testing Experiment Significance Calculator", "Statistical Outlier Detection Pipeline with Z-score and IQR"]
        },
        "advanced": {
            "topics": ["ANOVA (Analysis of Variance) for multiple group comparisons", "Linear regression assumptions: Linearity, Homoscedasticity, Normality of residuals, and Multicollinearity (VIF)", "Bayesian inference: Prior probability, Likelihood, and Posterior distribution", "Power analysis and sample size determination for experiment design"],
            "major_projects": ["Complete Statistical A/B Testing Framework with Sample Size Sizing, Sequential Testing, and False Discovery Rate Correction"]
        },
        "interview_questions": [
            {"q": "What is a p-value in hypothesis testing?", "a": "A p-value is the probability of observing test results at least as extreme as the actual observed results, assuming the null hypothesis (H0) is true. If p < alpha (typically 0.05), we reject the null hypothesis."},
            {"q": "Explain the Central Limit Theorem.", "a": "The Central Limit Theorem states that as sample size increases (typically n â‰¥ 30), the sampling distribution of the sample mean approaches a normal distribution, regardless of the underlying population's shape."}
        ],
        "learning_resources": ["Naked Statistics by Charles Wheelan", "Practical Statistics for Data Scientists by Peter Bruce", "StatQuest with Josh Starmer YouTube Channel"]
    },
    "project_management": {
        "id": "project_management",
        "name": "Agile & Project Management",
        "category": "Business & Professional",
        "intro": "The methodologies, frameworks, and leadership practices required to initiate, plan, execute, control, and close software and technical projects successfully.",
        "definition": "Project management is the application of knowledge, skills, tools, and techniques to project activities to meet project requirements and achieve business value.",
        "prerequisites": ["Basic workplace or software development understanding"],
        "learning_time": "4-6 weeks",
        "related_skills": ["Jira", "Scrum", "Product Management", "Leadership", "Communication"],
        "next_steps": ["Earn Scrum Master (PSM I) or PMP certification", "Manage real sprints on Jira or Linear", "Master stakeholder management"],
        "beginner": {
            "topics": ["Project lifecycle: Initiation, Planning, Execution, Monitoring, and Closing", "Waterfall vs Agile methodology: Differences, pros, and cons", "Scrum framework: Roles (Product Owner, Scrum Master, Developers)", "Scrum artifacts: Product Backlog, Sprint Backlog, Increment", "Scrum ceremonies: Sprint Planning, Daily Standup, Sprint Review, Sprint Retrospective"],
            "syntax_guide": "User stories follow the format: 'As a [user], I want [action] so that [business value]'. User stories must include clear Acceptance Criteria.",
            "code_example": (
                "-- User Story Example:\n"
                "Title: Google Speech API Voice Toggle\n"
                "As a: Carrevo learner\n"
                "I want to: Toggle spoken audio replies on and off with a single click\n"
                "So that: I can comfortably study in quiet environments without disrupting others.\n\n"
                "Acceptance Criteria:\n"
                "1. Header displays a visible voice toggle button with mute/unmute icons.\n"
                "2. When disabled, window.speechSynthesis cancels any ongoing audio.\n"
                "3. Setting persists in the browser during the session."
            ),
            "expected_output": "High-clarity user story ready for sprint backlog estimation and development.",
            "exercises": [
                "Write 3 complete user stories with acceptance criteria for a user login system.",
                "Calculate team velocity given the completed story points over the last 3 sprints (24, 28, 26)."
            ]
        },
        "intermediate": {
            "topics": ["Kanban methodology: Work-in-Progress (WIP) limits and continuous flow", "Story point estimation techniques (Planning Poker, T-shirt sizing, Fibonacci sequence)", "Risk management: Risk register, probability-impact matrix, and mitigation strategies", "Tools: Jira, Linear, Trello, and Notion for sprint boards and burndown charts"],
            "assignments": ["Create a complete Jira project backlog with 15 estimated user stories, epics, and a 2-week sprint plan."],
            "mini_projects": ["Sprint Planning & Backlog Grooming Blueprint", "Project Risk Assessment & Mitigation Matrix"]
        },
        "advanced": {
            "topics": ["Critical Path Method (CPM) and Gantt Chart scheduling", "Earned Value Management (EVM): Cost Variance (CV) and Schedule Variance (SV)", "Scaling Agile: SAFe, LeSS, and Spotify Squads model", "Stakeholder communication, change management, and executive status reporting"],
            "major_projects": ["Comprehensive Project Charter and Execution Plan for a 6-Month Enterprise Software Migration"]
        },
        "interview_questions": [
            {"q": "How does Agile differ from traditional Waterfall project management?", "a": "Waterfall is sequential and rigid; requirements are locked upfront and testing happens at the end, making changes expensive. Agile is iterative and flexible; software is built and delivered in short 2-week increments, allowing continuous feedback and adaptation."},
            {"q": "What is the purpose of Work-In-Progress (WIP) limits in Kanban?", "a": "WIP limits prevent bottlenecks, reduce multitasking context-switching, and expose workflow blockages, ensuring teams complete active work before starting new tasks (stop starting, start finishing)."}
        ],
        "learning_resources": ["Scrum Guide (scrumguides.org by Schwaber & Sutherland)", "Agile Estimating and Planning by Mike Cohn", "A Guide to the Project Management Body of Knowledge (PMBOK)"]
    },
    "computer_fundamentals": {
        "id": "computer_fundamentals",
        "name": "Computer Fundamentals & Architecture",
        "category": "Computer Science & Academic",
        "intro": "The core foundations of how computers work: binary logic, CPU execution cycles, memory hierarchy, and hardware-software interaction.",
        "definition": "Computer fundamentals covers the architecture, organization, and basic principles of computing systems from binary arithmetic to CPU pipelines.",
        "prerequisites": ["None - perfect starting point for beginners!"],
        "learning_time": "4-6 weeks",
        "related_skills": ["Operating Systems", "C", "Programming Basics", "Hardware"],
        "next_steps": ["Learn C programming", "Explore Operating Systems internals", "Learn computer networking"],
        "beginner": {
            "topics": ["Binary (Base-2), Hexadecimal (Base-16), and Decimal number systems", "Bits, Bytes, Kilobytes, Megabytes, Gigabytes, and Terabytes", "Computer hardware components: CPU, RAM, ROM, SSD/HDD, Motherboard, GPU", "Von Neumann architecture: ALU, Control Unit, Registers, Memory, and I/O", "The Fetch-Decode-Execute CPU instruction cycle"],
            "syntax_guide": "1 Byte = 8 Bits. 1 Hex character represents 4 bits (a nibble). Binary numbers use 0 and 1; Hexadecimal uses 0-9 and A-F.",
            "code_example": (
                "# Binary and Hexadecimal conversions in Python\n"
                "number = 42\n"
                "binary_rep = bin(number)      # '0b101010'\n"
                "hex_rep = hex(number)         # '0x2a'\n\n"
                "print(f\"Decimal: {number}\")\n"
                "print(f\"Binary:  {binary_rep}\")\n"
                "print(f\"Hex:     {hex_rep}\")"
            ),
            "expected_output": "Decimal: 42\nBinary:  0b101010\nHex:     0x2a",
            "exercises": [
                "Convert the binary number 11010110 to its decimal and hexadecimal equivalents.",
                "Explain the function of each step in the CPU Fetch-Decode-Execute cycle."
            ]
        },
        "intermediate": {
            "topics": ["Logic gates (AND, OR, NOT, NAND, NOR, XOR) and truth tables", "Combinational logic: Adders (Half Adder, Full Adder), Multiplexers", "Sequential logic: Flip-Flops and registers for memory storage", "Memory hierarchy: CPU Registers > L1/L2/L3 Cache > RAM > SSD > Network Storage", "Instruction Set Architecture (ISA): x86 vs ARM vs RISC-V"],
            "assignments": ["Design a 1-bit Full Adder circuit using basic logic gates (AND, OR, XOR) and verify its truth table."],
            "mini_projects": ["Logic Gate Simulator in Python", "Binary Arithmetic & Bitwise Calculator"]
        },
        "advanced": {
            "topics": ["Pipelining and pipeline hazards (Data hazards, Control hazards, Structural hazards)", "Cache coherence and memory caching strategies", "Superscalar execution and branch prediction", "Virtualization and hardware-assisted virtualization (Intel VT-x / AMD-V)"],
            "major_projects": ["8-Bit CPU Architecture Simulator in Python executing basic Assembly instructions (LOAD, ADD, STORE, JUMP)"]
        },
        "interview_questions": [
            {"q": "What is the Memory Hierarchy and why is it structured as a pyramid?", "a": "The memory hierarchy balances speed, cost, and capacity. The fastest storage (CPU registers, L1/L2/L3 cache) is physically closest to the CPU but is expensive and small. The slowest storage (hard drives, cloud) is cheap and huge but orders of magnitude slower to access."},
            {"q": "What is the difference between RISC and CISC architectures?", "a": "CISC (like Intel x86) has large, complex instruction sets where a single instruction can execute multi-step operations. RISC (like ARM and RISC-V) has a reduced, simple instruction set where instructions execute in a single cycle, optimizing power efficiency and pipelining."}
        ],
        "learning_resources": ["Code: The Hidden Language of Computer Hardware and Software by Charles Petzold", "Computer Organization and Design by Patterson & Hennessy", "Crash Course Computer Science YouTube Series"]
    }
}
