# ═══════════════════════════════════════════════════
#  50+ Languages Database
# ═══════════════════════════════════════════════════

LANGUAGE_MAP = {
    # ── Python Family ──
    ".py": {
        "language": "Python",
        "icon": "🐍",
        "color": "#3776AB",
        "run_command": "python {file}",
        "install_command": "pip install -r requirements.txt",
        "env_setup": "python -m venv venv && source venv/bin/activate",
        "shebang": ["#!/usr/bin/python", "#!/usr/bin/env python"],
    },
    ".pyw": {
        "language": "Python (GUI)",
        "icon": "🐍",
        "color": "#3776AB",
        "run_command": "pythonw {file}",
        "install_command": "pip install -r requirements.txt",
        "env_setup": "python -m venv venv && source venv/bin/activate",
        "shebang": [],
    },
    ".ipy": {
        "language": "Python (Jupyter)",
        "icon": "🐍",
        "color": "#3776AB",
        "run_command": "jupyter notebook {file}",
        "install_command": "pip install jupyter",
        "env_setup": "",
        "shebang": [],
    },

    # ── JavaScript Family ──
    ".js": {
        "language": "JavaScript",
        "icon": "⚡",
        "color": "#F7DF1E",
        "run_command": "node {file}",
        "install_command": "npm install",
        "env_setup": "node --version && npm --version",
        "shebang": ["#!/usr/bin/node"],
    },
    ".mjs": {
        "language": "JavaScript (ES Module)",
        "icon": "⚡",
        "color": "#F7DF1E",
        "run_command": "node {file}",
        "install_command": "npm install",
        "env_setup": "",
        "shebang": [],
    },
    ".cjs": {
        "language": "JavaScript (CommonJS)",
        "icon": "⚡",
        "color": "#F7DF1E",
        "run_command": "node {file}",
        "install_command": "npm install",
        "env_setup": "",
        "shebang": [],
    },
    ".jsx": {
        "language": "JavaScript (React JSX)",
        "icon": "⚛️",
        "color": "#61DAFB",
        "run_command": "npm start",
        "install_command": "npm install",
        "env_setup": "",
        "shebang": [],
    },

    # ── TypeScript Family ──
    ".ts": {
        "language": "TypeScript",
        "icon": "🔷",
        "color": "#3178C6",
        "run_command": "ts-node {file}",
        "install_command": "npm install",
        "env_setup": "npm install -g typescript ts-node",
        "shebang": [],
    },
    ".tsx": {
        "language": "TypeScript (React TSX)",
        "icon": "⚛️",
        "color": "#3178C6",
        "run_command": "npm start",
        "install_command": "npm install",
        "env_setup": "",
        "shebang": [],
    },

    # ── Web Technologies ──
    ".html": {
        "language": "HTML",
        "icon": "🌐",
        "color": "#E34F26",
        "run_command": "Open in browser",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".css": {
        "language": "CSS",
        "icon": "🎨",
        "color": "#1572B6",
        "run_command": "Linked with HTML",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".scss": {
        "language": "SCSS",
        "icon": "🎨",
        "color": "#CC6699",
        "run_command": "sass {file} output.css",
        "install_command": "npm install -g sass",
        "env_setup": "",
        "shebang": [],
    },
    ".less": {
        "language": "LESS",
        "icon": "🎨",
        "color": "#1D365D",
        "run_command": "lessc {file} output.css",
        "install_command": "npm install -g less",
        "env_setup": "",
        "shebang": [],
    },
    ".vue": {
        "language": "Vue.js",
        "icon": "💚",
        "color": "#4FC08D",
        "run_command": "npm run serve",
        "install_command": "npm install",
        "env_setup": "",
        "shebang": [],
    },
    ".svelte": {
        "language": "Svelte",
        "icon": "🔥",
        "color": "#FF3E00",
        "run_command": "npm run dev",
        "install_command": "npm install",
        "env_setup": "",
        "shebang": [],
    },

    # ── Java Family ──
    ".java": {
        "language": "Java",
        "icon": "☕",
        "color": "#ED8B00",
        "run_command": "java {file_no_ext}",
        "install_command": "mvn install OR gradle build",
        "env_setup": "Install JDK 17+",
        "shebang": [],
    },
    ".jar": {
        "language": "Java (Compiled)",
        "icon": "☕",
        "color": "#ED8B00",
        "run_command": "java -jar {file}",
        "install_command": "",
        "env_setup": "Install JRE 17+",
        "shebang": [],
    },
    ".kt": {
        "language": "Kotlin",
        "icon": "🟣",
        "color": "#7F52FF",
        "run_command": "kotlin {file_no_ext}",
        "install_command": "gradle build",
        "env_setup": "Install Kotlin compiler",
        "shebang": [],
    },
    ".kts": {
        "language": "Kotlin Script",
        "icon": "🟣",
        "color": "#7F52FF",
        "run_command": "kotlin {file}",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".scala": {
        "language": "Scala",
        "icon": "🔴",
        "color": "#DC322F",
        "run_command": "scala {file}",
        "install_command": "sbt package",
        "env_setup": "Install Scala + sbt",
        "shebang": [],
    },
    ".groovy": {
        "language": "Groovy",
        "icon": "🟤",
        "color": "#4298B8",
        "run_command": "groovy {file}",
        "install_command": "",
        "env_setup": "Install Groovy SDK",
        "shebang": [],
    },

    # ── C Family ──
    ".c": {
        "language": "C",
        "icon": "🔧",
        "color": "#A8B9CC",
        "run_command": "./a.out  (after: gcc {file})",
        "install_command": "",
        "env_setup": "gcc {file} -o output",
        "shebang": [],
    },
    ".h": {
        "language": "C Header",
        "icon": "🔧",
        "color": "#A8B9CC",
        "run_command": "Header file (included in .c)",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".cpp": {
        "language": "C++",
        "icon": "⚙️",
        "color": "#00599C",
        "run_command": "./a.out  (after: g++ {file})",
        "install_command": "",
        "env_setup": "g++ {file} -o output",
        "shebang": [],
    },
    ".hpp": {
        "language": "C++ Header",
        "icon": "⚙️",
        "color": "#00599C",
        "run_command": "Header file (included in .cpp)",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".cc": {
        "language": "C++",
        "icon": "⚙️",
        "color": "#00599C",
        "run_command": "./a.out  (after: g++ {file})",
        "install_command": "",
        "env_setup": "g++ {file} -o output",
        "shebang": [],
    },
    ".csharp": {
        "language": "C#",
        "icon": "💜",
        "color": "#239120",
        "run_command": "dotnet run",
        "install_command": "dotnet restore",
        "env_setup": "Install .NET SDK",
        "shebang": [],
    },
    ".cs": {
        "language": "C#",
        "icon": "💜",
        "color": "#239120",
        "run_command": "dotnet run",
        "install_command": "dotnet restore",
        "env_setup": "Install .NET SDK",
        "shebang": [],
    },
    ".vb": {
        "language": "VB.NET",
        "icon": "💜",
        "color": "#512BD4",
        "run_command": "dotnet run",
        "install_command": "dotnet restore",
        "env_setup": "Install .NET SDK",
        "shebang": [],
    },
    ".f": {
        "language": "Fortran",
        "icon": "🔢",
        "color": "#734F96",
        "run_command": "./a.out  (after: gfortran {file})",
        "install_command": "",
        "env_setup": "gfortran {file} -o output",
        "shebang": [],
    },
    ".f90": {
        "language": "Fortran 90",
        "icon": "🔢",
        "color": "#734F96",
        "run_command": "./a.out  (after: gfortran {file})",
        "install_command": "",
        "env_setup": "gfortran {file} -o output",
        "shebang": [],
    },

    # ── Rust & Go ──
    ".rs": {
        "language": "Rust",
        "icon": "🦀",
        "color": "#CE422B",
        "run_command": "cargo run",
        "install_command": "cargo build",
        "env_setup": "Install Rust: curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh",
        "shebang": [],
    },
    ".go": {
        "language": "Go",
        "icon": "🔵",
        "color": "#00ADD8",
        "run_command": "go run {file}",
        "install_command": "go mod download",
        "env_setup": "Install Go: https://go.dev/dl/",
        "shebang": [],
    },

    # ── Scripting Languages ──
    ".rb": {
        "language": "Ruby",
        "icon": "💎",
        "color": "#CC342D",
        "run_command": "ruby {file}",
        "install_command": "bundle install",
        "env_setup": "Install Ruby: rbenv install",
        "shebang": ["#!/usr/bin/ruby", "#!/usr/bin/env ruby"],
    },
    ".php": {
        "language": "PHP",
        "icon": "🐘",
        "color": "#777BB4",
        "run_command": "php {file}",
        "install_command": "composer install",
        "env_setup": "Install PHP 8+",
        "shebang": ["#!/usr/bin/php"],
    },
    ".perl": {
        "language": "Perl",
        "icon": "🐪",
        "color": "#39457E",
        "run_command": "perl {file}",
        "install_command": "cpanm Module::Name",
        "env_setup": "Install Perl",
        "shebang": ["#!/usr/bin/perl"],
    },
    ".pl": {
        "language": "Perl",
        "icon": "🐪",
        "color": "#39457E",
        "run_command": "perl {file}",
        "install_command": "cpanm Module::Name",
        "env_setup": "Install Perl",
        "shebang": ["#!/usr/bin/perl"],
    },
    ".lua": {
        "language": "Lua",
        "icon": "🌙",
        "color": "#000080",
        "run_command": "lua {file}",
        "install_command": "luarocks install module",
        "env_setup": "Install Lua",
        "shebang": ["#!/usr/bin/lua"],
    },
    ".r": {
        "language": "R",
        "icon": "📊",
        "color": "#276DC3",
        "run_command": "Rscript {file}",
        "install_command": "R -e \"install.packages(c('package1','package2'))\"",
        "env_setup": "Install R: https://cran.r-project.org/",
        "shebang": ["#!/usr/bin/Rscript"],
    },
    ".R": {
        "language": "R",
        "icon": "📊",
        "color": "#276DC3",
        "run_command": "Rscript {file}",
        "install_command": "R -e \"install.packages(c('package1','package2'))\"",
        "env_setup": "Install R",
        "shebang": [],
    },

    # ── Shell Scripts ──
    ".sh": {
        "language": "Bash Shell",
        "icon": "🖥️",
        "color": "#4EAA25",
        "run_command": "bash {file}  OR  chmod +x {file} && ./{file}",
        "install_command": "",
        "env_setup": "",
        "shebang": ["#!/bin/bash", "#!/bin/sh", "#!/usr/bin/env bash"],
    },
    ".bash": {
        "language": "Bash Shell",
        "icon": "🖥️",
        "color": "#4EAA25",
        "run_command": "bash {file}",
        "install_command": "",
        "env_setup": "",
        "shebang": ["#!/bin/bash"],
    },
    ".zsh": {
        "language": "Zsh Shell",
        "icon": "🖥️",
        "color": "#4EAA25",
        "run_command": "zsh {file}",
        "install_command": "",
        "env_setup": "",
        "shebang": ["#!/bin/zsh"],
    },
    ".fish": {
        "language": "Fish Shell",
        "icon": "🐟",
        "color": "#4EAA25",
        "run_command": "fish {file}",
        "install_command": "",
        "env_setup": "Install fish shell",
        "shebang": ["#!/usr/bin/fish"],
    },
    ".ps1": {
        "language": "PowerShell",
        "icon": "💻",
        "color": "#012456",
        "run_command": "powershell -File {file}",
        "install_command": "",
        "env_setup": "Windows PowerShell",
        "shebang": [],
    },

    # ── Mobile Development ──
    ".dart": {
        "language": "Dart (Flutter)",
        "icon": "📱",
        "color": "#0175C2",
        "run_command": "flutter run",
        "install_command": "flutter pub get",
        "env_setup": "Install Flutter SDK",
        "shebang": [],
    },
    ".swift": {
        "language": "Swift (iOS)",
        "icon": "🍎",
        "color": "#FA7343",
        "run_command": "swift {file}",
        "install_command": "",
        "env_setup": "Install Xcode (macOS only)",
        "shebang": ["#!/usr/bin/swift"],
    },

    # ── Database ──
    ".sql": {
        "language": "SQL",
        "icon": "🗄️",
        "color": "#336791",
        "run_command": "mysql -u root -p database < {file}",
        "install_command": "",
        "env_setup": "Install MySQL/PostgreSQL client",
        "shebang": [],
    },
    ".prisma": {
        "language": "Prisma Schema",
        "icon": "🗄️",
        "color": "#2D3748",
        "run_command": "npx prisma db push",
        "install_command": "npm install prisma",
        "env_setup": "",
        "shebang": [],
    },

    # ── DevOps & Config ──
    ".dockerfile": {
        "language": "Docker",
        "icon": "🐳",
        "color": "#2496ED",
        "run_command": "docker build -t myapp . && docker run -p 8000:8000 myapp",
        "install_command": "Install Docker",
        "env_setup": "Install Docker Desktop",
        "shebang": [],
    },
    ".yml": {
        "language": "YAML (Config)",
        "icon": "📄",
        "color": "#CB171E",
        "run_command": "Config file - not executable",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".yaml": {
        "language": "YAML (Config)",
        "icon": "📄",
        "color": "#CB171E",
        "run_command": "Config file - not executable",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".toml": {
        "language": "TOML (Config)",
        "icon": "📄",
        "color": "#9C4221",
        "run_command": "Config file - not executable",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".ini": {
        "language": "INI (Config)",
        "icon": "📄",
        "color": "#6B6B6B",
        "run_command": "Config file - not executable",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".env": {
        "language": "Environment Variables",
        "icon": "🔐",
        "color": "#ECD53F",
        "run_command": "Source: source .env OR load in code",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },

    # ── Markup & Data ──
    ".xml": {
        "language": "XML",
        "icon": "📋",
        "color": "#0060AC",
        "run_command": "Data/Config file",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".json": {
        "language": "JSON",
        "icon": "📋",
        "color": "#292929",
        "run_command": "Data/Config file",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".md": {
        "language": "Markdown",
        "icon": "📝",
        "color": "#083FA1",
        "run_command": "Documentation file",
        "install_command": "",
        "env_setup": "",
        "shebang": [],
    },
    ".graphql": {
        "language": "GraphQL",
        "icon": "◈",
        "color": "#E10098",
        "run_command": "Apollo Server / GraphQL Yoga",
        "install_command": "npm install graphql",
        "env_setup": "",
        "shebang": [],
    },
    ".proto": {
        "language": "Protocol Buffers",
        "icon": "📡",
        "color": "#B5C4E1",
        "run_command": "protoc --python_out=. {file}",
        "install_command": "pip install grpcio-tools",
        "env_setup": "Install protobuf compiler",
        "shebang": [],
    },

    # ── Other ──
    ".ex": {
        "language": "Elixir",
        "icon": "💧",
        "color": "#6E4A7E",
        "run_command": "elixir {file}",
        "install_command": "mix deps.get",
        "env_setup": "Install Elixir",
        "shebang": ["#!/usr/bin/elixir"],
    },
    ".exs": {
        "language": "Elixir Script",
        "icon": "💧",
        "color": "#6E4A7E",
        "run_command": "elixir {file}",
        "install_command": "mix deps.get",
        "env_setup": "",
        "shebang": [],
    },
    ".erl": {
        "language": "Erlang",
        "icon": "📞",
        "color": "#B83998",
        "run_command": "erlc {file} && erl -noshell -s module function -s init stop",
        "install_command": "",
        "env_setup": "Install Erlang/OTP",
        "shebang": [],
    },
    ".clj": {
        "language": "Clojure",
        "icon": "🟢",
        "color": "#5881D8",
        "run_command": "clj {file} OR lein run",
        "install_command": "",
        "env_setup": "Install Clojure/Leiningen",
        "shebang": [],
    },
    ".hs": {
        "language": "Haskell",
        "icon": "🟣",
        "color": "#5D4F85",
        "run_command": "runhaskell {file}",
        "install_command": "cabal install",
        "env_setup": "Install GHC + Cabal",
        "shebang": [],
    },
    ".jl": {
        "language": "Julia",
        "icon": "🟣",
        "color": "#9558B2",
        "run_command": "julia {file}",
        "install_command": "julia -e 'using Pkg; Pkg.activate(\".\"); Pkg.instantiate()'",
        "env_setup": "Install Julia: https://julialang.org/downloads/",
        "shebang": [],
    },
    ".nim": {
        "language": "Nim",
        "icon": "👑",
        "color": "#FFE953",
        "run_command": "nim run {file}",
        "install_command": "nimble install",
        "env_setup": "Install Nim: https://nim-lang.org/install.html",
        "shebang": [],
    },
    ".zig": {
        "language": "Zig",
        "icon": "🦎",
        "color": "#F7A41D",
        "run_command": "zig run {file}",
        "install_command": "",
        "env_setup": "Install Zig: https://ziglang.org/download/",
        "shebang": [],
    },
    ".v": {
        "language": "V (Vlang)",
        "icon": "🟣",
        "color": "#5F87BA",
        "run_command": "v run {file}",
        "install_command": "",
        "env_setup": "Install V: https://vlang.io/",
        "shebang": [],
    },
    ".wasm": {
        "language": "WebAssembly",
        "icon": "🌐",
        "color": "#654FF0",
        "run_command": "wasmtime {file} OR node {file}",
        "install_command": "",
        "env_setup": "Install wasmtime runtime",
        "shebang": [],
    },
    ".tf": {
        "language": "Terraform (HCL)",
        "icon": "🏗️",
        "color": "#7B42BC",
        "run_command": "terraform apply",
        "install_command": "",
        "env_setup": "Install Terraform CLI",
        "shebang": [],
    },
}


# ═══════════════════════════════════════════════════
#  Config Files → Project Type Detection
# ═══════════════════════════════════════════════════

CONFIG_FILE_MAP = {
    # Python
    "requirements.txt":       {"type": "Python", "icon": "🐍", "priority": 10},
    "Pipfile":                {"type": "Python (Pipenv)", "icon": "🐍", "priority": 10},
    "Pipfile.lock":           {"type": "Python (Pipenv)", "icon": "🐍", "priority": 5},
    "pyproject.toml":         {"type": "Python", "icon": "🐍", "priority": 10},
    "setup.py":               {"type": "Python", "icon": "🐍", "priority": 10},
    "setup.cfg":              {"type": "Python", "icon": "🐍", "priority": 8},
    "poetry.lock":            {"type": "Python (Poetry)", "icon": "🐍", "priority": 10},
    "conda.yml":              {"type": "Python (Conda)", "icon": "🐍", "priority": 8},
    "environment.yml":        {"type": "Python (Conda)", "icon": "🐍", "priority": 8},

    # Node.js
    "package.json":           {"type": "Node.js", "icon": "⚡", "priority": 10},
    "package-lock.json":      {"type": "Node.js", "icon": "⚡", "priority": 5},
    "yarn.lock":              {"type": "Node.js (Yarn)", "icon": "⚡", "priority": 5},
    "pnpm-lock.yaml":         {"type": "Node.js (pnpm)", "icon": "⚡", "priority": 5},
    ".nvmrc":                 {"type": "Node.js", "icon": "⚡", "priority": 6},
    ".node-version":          {"type": "Node.js", "icon": "⚡", "priority": 6},

    # Go
    "go.mod":                 {"type": "Go", "icon": "🔵", "priority": 10},
    "go.sum":                 {"type": "Go", "icon": "🔵", "priority": 5},

    # Rust
    "Cargo.toml":             {"type": "Rust", "icon": "🦀", "priority": 10},
    "Cargo.lock":             {"type": "Rust", "icon": "🦀", "priority": 5},

    # Java
    "pom.xml":                {"type": "Java (Maven)", "icon": "☕", "priority": 10},
    "build.gradle":           {"type": "Java (Gradle)", "icon": "☕", "priority": 10},
    "build.gradle.kts":       {"type": "Java (Gradle Kotlin)", "icon": "☕", "priority": 10},
    "gradlew":                {"type": "Java (Gradle)", "icon": "☕", "priority": 8},
    "settings.gradle":        {"type": "Java (Gradle)", "icon": "☕", "priority": 6},

    # C#
    ".csproj":                {"type": "C# / .NET", "icon": "💜", "priority": 10},
    ".sln":                   {"type": "C# / .NET Solution", "icon": "💜", "priority": 10},

    # PHP
    "composer.json":          {"type": "PHP", "icon": "🐘", "priority": 10},
    "composer.lock":          {"type": "PHP", "icon": "🐘", "priority": 5},

    # Ruby
    "Gemfile":                {"type": "Ruby", "icon": "💎", "priority": 10},
    "Gemfile.lock":           {"type": "Ruby", "icon": "💎", "priority": 5},
    ".ruby-version":          {"type": "Ruby", "icon": "💎", "priority": 6},

    # Dart/Flutter
    "pubspec.yaml":           {"type": "Dart/Flutter", "icon": "📱", "priority": 10},
    "pubspec.lock":           {"type": "Dart/Flutter", "icon": "📱", "priority": 5},

    # Elixir
    "mix.exs":                {"type": "Elixir", "icon": "💧", "priority": 10},

    # Haskell
    "cabal.project":          {"type": "Haskell", "icon": "🟣", "priority": 10},
    "stack.yaml":             {"type": "Haskell (Stack)", "icon": "🟣", "priority": 10},

    # Julia
    "Project.toml":           {"type": "Julia", "icon": "🟣", "priority": 10},
    "Manifest.toml":          {"type": "Julia", "icon": "🟣", "priority": 5},

    # DevOps
    "Dockerfile":             {"type": "Docker", "icon": "🐳", "priority": 10},
    "docker-compose.yml":     {"type": "Docker Compose", "icon": "🐳", "priority": 10},
    "docker-compose.yaml":    {"type": "Docker Compose", "icon": "🐳", "priority": 10},

    # Terraform
    "main.tf":                {"type": "Terraform", "icon": "🏗️", "priority": 10},

    # Database
    "prisma.schema":          {"type": "Prisma ORM", "icon": "🗄️", "priority": 10},

    # Mobile
    "Podfile":                {"type": "iOS (CocoaPods)", "icon": "🍎", "priority": 10},
    "pubspec.yaml":           {"type": "Flutter", "icon": "📱", "priority": 10},

    # General
    "Makefile":               {"type": "Make/C/C++", "icon": "🔧", "priority": 8},
    "CMakeLists.txt":         {"type": "C/C++ (CMake)", "icon": "🔧", "priority": 10},
    "Meson.build":            {"type": "C/C++ (Meson)", "icon": "🔧", "priority": 10},
}


# ═══════════════════════════════════════════════════
#  Ignore Files/Folders (Scan nahi karna)
# ═══════════════════════════════════════════════════

IGNORE_DIRS = {
    "node_modules", ".git", "__pycache__", ".idea", ".vscode",
    "venv", "env", ".venv", "dist", "build", ".next", ".nuxt",
    "target", "bin", "obj", ".gradle", ".mvn", ".cache",
    "coverage", ".tox", ".mypy_cache", ".pytest_cache",
    "vendor", "bower_components", ".terraform",
    ".serverless", "wandb", "outputs",
}

IGNORE_FILES = {
    ".gitkeep", ".DS_Store", "Thumbs.db", ".gitignore",
    "*.pyc", "*.pyo", "*.so", "*.dylib", "*.dll",
    "*.min.js", "*.min.css", "*.map",
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml",
    "go.sum", "Cargo.lock", "composer.lock", "Gemfile.lock",
}


# ═══════════════════════════════════════════════════
#  File size limit (bytes) - 500KB tak padhenge
# ═══════════════════════════════════════════════════

MAX_FILE_SIZE = 512000  # 500KB
MAX_FILES_TO_READ = 50  # AI ke liye max files