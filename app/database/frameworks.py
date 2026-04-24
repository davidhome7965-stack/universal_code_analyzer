# ═══════════════════════════════════════════════════
#  Framework Detection Rules
# ═══════════════════════════════════════════════════

FRAMEWORK_RULES = {
    # ── Python Frameworks ──
    "Django": {
        "language": "Python",
        "icon": "🎸",
        "detection": [
            {"file": "manage.py", "type": "exists"},
            {"file": "settings.py", "type": "contains", "pattern": "django"},
            {"file": "requirements.txt", "type": "contains", "pattern": "django"},
            {"file": "pyproject.toml", "type": "contains", "pattern": "django"},
        ],
        "run_command": "python manage.py runserver",
        "setup_steps": [
            "pip install -r requirements.txt",
            "python manage.py migrate",
            "python manage.py runserver",
        ],
    },
    "Flask": {
        "language": "Python",
        "icon": "🌶️",
        "detection": [
            {"file": "requirements.txt", "type": "contains", "pattern": "flask"},
            {"file": "pyproject.toml", "type": "contains", "pattern": "flask"},
            {"file": "*.py", "type": "contains", "pattern": "from flask import"},
            {"file": "*.py", "type": "contains", "pattern": "import flask"},
        ],
        "run_command": "flask run",
        "setup_steps": [
            "pip install -r requirements.txt",
            "export FLASK_APP=app.py",
            "flask run",
        ],
    },
    "FastAPI": {
        "language": "Python",
        "icon": "⚡",
        "detection": [
            {"file": "requirements.txt", "type": "contains", "pattern": "fastapi"},
            {"file": "pyproject.toml", "type": "contains", "pattern": "fastapi"},
            {"file": "*.py", "type": "contains", "pattern": "from fastapi import"},
            {"file": "*.py", "type": "contains", "pattern": "import fastapi"},
        ],
        "run_command": "uvicorn main:app --reload",
        "setup_steps": [
            "pip install -r requirements.txt",
            "uvicorn main:app --reload",
        ],
    },
    "Streamlit": {
        "language": "Python",
        "icon": "📊",
        "detection": [
            {"file": "requirements.txt", "type": "contains", "pattern": "streamlit"},
            {"file": "*.py", "type": "contains", "pattern": "import streamlit"},
        ],
        "run_command": "streamlit run app.py",
        "setup_steps": [
            "pip install -r requirements.txt",
            "streamlit run app.py",
        ],
    },
    "Celery": {
        "language": "Python",
        "icon": "🥬",
        "detection": [
            {"file": "requirements.txt", "type": "contains", "pattern": "celery"},
            {"file": "*.py", "type": "contains", "pattern": "from celery import"},
        ],
        "run_command": "celery -A tasks worker --loglevel=info",
        "setup_steps": [
            "pip install -r requirements.txt",
            "celery -A celery_app worker --loglevel=info",
        ],
    },
    "Scrapy": {
        "language": "Python",
        "icon": "🕷️",
        "detection": [
            {"file": "requirements.txt", "type": "contains", "pattern": "scrapy"},
            {"file": "scrapy.cfg", "type": "exists"},
        ],
        "run_command": "scrapy crawl spider_name",
        "setup_steps": [
            "pip install -r requirements.txt",
            "scrapy crawl spider_name",
        ],
    },

    # ── JavaScript/TypeScript Frameworks ──
    "React": {
        "language": "JavaScript",
        "icon": "⚛️",
        "detection": [
            {"file": "package.json", "type": "contains", "pattern": "react"},
            {"file": "*.jsx", "type": "contains", "pattern": "from 'react'"},
            {"file": "*.tsx", "type": "contains", "pattern": "from 'react'"},
        ],
        "run_command": "npm start",
        "setup_steps": [
            "npm install",
            "npm start",
        ],
    },
    "Next.js": {
        "language": "JavaScript",
        "icon": "▲",
        "detection": [
            {"file": "package.json", "type": "contains", "pattern": "next"},
            {"file": "next.config.js", "type": "exists"},
            {"file": "next.config.mjs", "type": "exists"},
        ],
        "run_command": "npm run dev",
        "setup_steps": [
            "npm install",
            "npm run dev",
        ],
    },
    "Vue.js": {
        "language": "JavaScript",
        "icon": "💚",
        "detection": [
            {"file": "package.json", "type": "contains", "pattern": "vue"},
            {"file": "*.vue", "type": "exists"},
        ],
        "run_command": "npm run serve",
        "setup_steps": [
            "npm install",
            "npm run serve",
        ],
    },
    "Angular": {
        "language": "TypeScript",
        "icon": "🅰️",
        "detection": [
            {"file": "package.json", "type": "contains", "pattern": "@angular/core"},
            {"file": "angular.json", "type": "exists"},
        ],
        "run_command": "ng serve",
        "setup_steps": [
            "npm install",
            "ng serve",
        ],
    },
    "Express.js": {
        "language": "JavaScript",
        "icon": "🚂",
        "detection": [
            {"file": "package.json", "type": "contains", "pattern": "express"},
            {"file": "*.js", "type": "contains", "pattern": "require('express')"},
            {"file": "*.js", "type": "contains", "pattern": "from 'express'"},
            {"file": "*.ts", "type": "contains", "pattern": "from 'express'"},
        ],
        "run_command": "node index.js",
        "setup_steps": [
            "npm install",
            "node index.js",
        ],
    },
    "NestJS": {
        "language": "TypeScript",
        "icon": "🐈",
        "detection": [
            {"file": "package.json", "type": "contains", "pattern": "@nestjs/core"},
            {"file": "nest-cli.json", "type": "exists"},
        ],
        "run_command": "npm run start:dev",
        "setup_steps": [
            "npm install",
            "npm run start:dev",
        ],
    },
    "Electron": {
        "language": "JavaScript",
        "icon": "🔌",
        "detection": [
            {"file": "package.json", "type": "contains", "pattern": "electron"},
        ],
        "run_command": "npm start",
        "setup_steps": [
            "npm install",
            "npm start",
        ],
    },
    "Svelte": {
        "language": "JavaScript",
        "icon": "🔥",
        "detection": [
            {"file": "package.json", "type": "contains", "pattern": "svelte"},
            {"file": "svelte.config.js", "type": "exists"},
        ],
        "run_command": "npm run dev",
        "setup_steps": [
            "npm install",
            "npm run dev",
        ],
    },

    # ── Java Frameworks ──
    "Spring Boot": {
        "language": "Java",
        "icon": "🍃",
        "detection": [
            {"file": "pom.xml", "type": "contains", "pattern": "spring-boot"},
            {"file": "build.gradle", "type": "contains", "pattern": "spring-boot"},
            {"file": "*.java", "type": "contains", "pattern": "@SpringBootApplication"},
        ],
        "run_command": "mvn spring-boot:run OR ./gradlew bootRun",
        "setup_steps": [
            "mvn clean install",
            "mvn spring-boot:run",
        ],
    },

    # ── PHP Frameworks ──
    "Laravel": {
        "language": "PHP",
        "icon": "🔴",
        "detection": [
            {"file": "composer.json", "type": "contains", "pattern": "laravel"},
            {"file": "artisan", "type": "exists"},
        ],
        "run_command": "php artisan serve",
        "setup_steps": [
            "composer install",
            "cp .env.example .env",
            "php artisan key:generate",
            "php artisan serve",
        ],
    },

    # ── Ruby Frameworks ──
    "Ruby on Rails": {
        "language": "Ruby",
        "icon": "💎",
        "detection": [
            {"file": "Gemfile", "type": "contains", "pattern": "rails"},
            {"file": "config/routes.rb", "type": "exists"},
        ],
        "run_command": "rails server",
        "setup_steps": [
            "bundle install",
            "rails db:migrate",
            "rails server",
        ],
    },

    # ── Go Frameworks ──
    "Gin": {
        "language": "Go",
        "icon": "🔵",
        "detection": [
            {"file": "go.mod", "type": "contains", "pattern": "gin-gonic"},
            {"file": "*.go", "type": "contains", "pattern": "github.com/gin-gonic/gin"},
        ],
        "run_command": "go run main.go",
        "setup_steps": [
            "go mod download",
            "go run main.go",
        ],
    },
    "Fiber": {
        "language": "Go",
        "icon": "🔵",
        "detection": [
            {"file": "go.mod", "type": "contains", "pattern": "gofiber"},
            {"file": "*.go", "type": "contains", "pattern": "github.com/gofiber/fiber"},
        ],
        "run_command": "go run main.go",
        "setup_steps": [
            "go mod download",
            "go run main.go",
        ],
    },

    # ── Rust Frameworks ──
    "Actix-Web": {
        "language": "Rust",
        "icon": "🦀",
        "detection": [
            {"file": "Cargo.toml", "type": "contains", "pattern": "actix-web"},
        ],
        "run_command": "cargo run",
        "setup_steps": [
            "cargo build",
            "cargo run",
        ],
    },
    "Rocket": {
        "language": "Rust",
        "icon": "🚀",
        "detection": [
            {"file": "Cargo.toml", "type": "contains", "pattern": "rocket"},
        ],
        "run_command": "cargo run",
        "setup_steps": [
            "cargo build",
            "cargo run",
        ],
    },

    # ── Mobile Frameworks ──
    "Flutter": {
        "language": "Dart",
        "icon": "📱",
        "detection": [
            {"file": "pubspec.yaml", "type": "contains", "pattern": "flutter"},
        ],
        "run_command": "flutter run",
        "setup_steps": [
            "flutter pub get",
            "flutter run",
        ],
    },
    "React Native": {
        "language": "JavaScript",
        "icon": "📱",
        "detection": [
            {"file": "package.json", "type": "contains", "pattern": "react-native"},
        ],
        "run_command": "npx react-native run-android OR npx react-native run-ios",
        "setup_steps": [
            "npm install",
            "npx react-native run-android",
        ],
    },

    # ── DevOps ──
    "Docker": {
        "language": "Docker",
        "icon": "🐳",
        "detection": [
            {"file": "Dockerfile", "type": "exists"},
        ],
        "run_command": "docker build -t app . && docker run -p 8000:8000 app",
        "setup_steps": [
            "docker build -t myapp .",
            "docker run -p 8000:8000 myapp",
        ],
    },
    "Docker Compose": {
        "language": "Docker",
        "icon": "🐳",
        "detection": [
            {"file": "docker-compose.yml", "type": "exists"},
            {"file": "docker-compose.yaml", "type": "exists"},
        ],
        "run_command": "docker-compose up",
        "setup_steps": [
            "docker-compose up --build",
        ],
    },
}


# ═══════════════════════════════════════════════════
#  Database Detection
# ═══════════════════════════════════════════════════

DATABASE_RULES = {
    "PostgreSQL": {
        "patterns": ["psycopg2", "postgresql", "postgres", "pg"],
        "icon": "🐘",
        "default_port": 5432,
    },
    "MySQL": {
        "patterns": ["mysql", "mysqlclient", "pymysql"],
        "icon": "🐬",
        "default_port": 3306,
    },
    "MongoDB": {
        "patterns": ["pymongo", "mongoose", "mongodb", "mongo"],
        "icon": "🍃",
        "default_port": 27017,
    },
    "SQLite": {
        "patterns": ["sqlite3", "sqlite", "better-sqlite3"],
        "icon": "📄",
        "default_port": None,
    },
    "Redis": {
        "patterns": ["redis", "ioredis", "redis-py"],
        "icon": "🔴",
        "default_port": 6379,
    },
    "Firebase": {
        "patterns": ["firebase", "firebase-admin"],
        "icon": "🔥",
        "default_port": None,
    },
    "Supabase": {
        "patterns": ["supabase", "@supabase/supabase-js"],
        "icon": "⚡",
        "default_port": 5432,
    },
}