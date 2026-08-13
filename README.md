# 🦉 Duolingo Clone — Functional Full-Stack Web Application

A pixel-faithful, responsive full-stack clone of Duolingo built with **Next.js 14 (TypeScript)** and **Python FastAPI** with **SQLite**. Replicates Duolingo's signature design system, gamified learning path, interactive multi-type lesson player, hearts & streak mechanics, audio pronunciation, and adaptive difficulty.

---

## 🚀 Key Features

### 1. 🗺️ Interactive Learning Path / Skill Tree
- Winding vertical zigzag path with Units, Thematic Skills, and Unit Checkpoints.
- Dynamic node states: Active (pulsing), In-Progress, Completed (checkmarks), Locked (padlocks), and Legendary (gold crowns).
- **Unit Guidebooks**: Grammar tips, key vocabulary, and cultural context per unit.
- Persistent Top Navigation bar displaying Spanish flag, Streak 🔥, Total XP ⚡, Gems 💎, and Hearts ❤️.

### 2. 🎮 Lesson Player (Core Loop)
- Sequence of interactive exercises across 5 distinct exercise types:
  1. **Multiple Choice**: 4 tactile option tiles with audio listening button.
  2. **Word Bank / Tap-the-Words**: Tap to place/remove word chips dynamically.
  3. **Match Pairs**: Interactive split-column vocabulary matching with instant visual/audio feedback.
  4. **Fill in the Blank**: Inline sentence completion with Spanish accent helpers (`á`, `é`, `í`, `ó`, `ú`, `ñ`).
  5. **Type Answer**: Free-form translation typing.
- Signature **Slide-up Feedback Bar**: Green for correct with "Nicely done!", Red for incorrect with correct answer and explanation.
- **Heart Loss & Out-of-Hearts Modal**: Lose 1 heart per wrong answer, refill with gems.
- **Celebration Modal**: Fanfare chime, full-screen particle confetti bursts, XP breakdown, speed timer, accuracy percentage, and Crown Level-up notifications.

### 3. 🧠 Adaptive Difficulty System
The backend tracks the learner's accuracy on each skill (`accuracy = correct_answers / total_questions`):
- **Accuracy ≥ 80%** → Increases difficulty and unlocks advanced exercises.
- **50% ≤ Accuracy < 80%** → Maintains standard difficulty.
- **Accuracy < 50%** → Automatically serves easier review questions and targeted reinforcement.

### 4. 🏆 Gamification & Progression
- **Streak Tracker**: Increments on daily lesson completion, persists in SQLite database.
- **Emerald League Leaderboard**: Seeded international leaderboard with ranks, flags, streaks, and XP totals.
- **Daily Quests**: XP targets, streak goals, and perfect lesson challenges with claimable gem rewards.
- **Gem Shop**: Full hearts refills, streak freezes, and double-or-nothing wagers.
- **Learner Profile**: Statistics cards, achievement badges, and customizable daily XP goals.
- **Sound System**: Custom Web Audio API synthesizer for dings/thuds/fanfares + Spanish Text-to-Speech audio.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Next.js 14 (App Router), React 18, TypeScript |
| **Styling** | Vanilla CSS Tokens & Modules (Duolingo brand colors & 3D tactile UI) |
| **Sound & Visuals** | Web Audio API synthesizer, Web Speech API (TTS), Canvas-Confetti |
| **Backend** | Python 3.11+, FastAPI, Uvicorn |
| **Database** | SQLite via SQLAlchemy ORM (WAL mode & foreign keys enabled) |

---

## 🗄️ Database Schema

```mermaid
erDiagram
    USERS ||--o{ USER_PROGRESS : has
    USERS ||--o{ USER_LESSON_HISTORY : records
    USERS ||--o{ XP_EVENTS : earns
    COURSES ||--|{ UNITS : contains
    UNITS ||--|{ SKILLS : contains
    SKILLS ||--|{ LESSONS : contains
    LESSONS ||--|{ EXERCISES : contains
    SKILLS ||--o{ USER_PROGRESS : tracks
    LESSONS ||--o{ USER_LESSON_HISTORY : logs

    USERS {
        int id PK
        string username
        string email
        int total_xp
        int current_streak
        int longest_streak
        int hearts
        int gems
        int daily_xp_goal
        int today_xp
    }

    COURSES {
        int id PK
        string name
        string flag_emoji
        string language_code
    }

    UNITS {
        int id PK
        int course_id FK
        string title
        string description
        string color
        text guidebook_text
    }

    SKILLS {
        int id PK
        int unit_id FK
        string title
        string icon_emoji
        int xp_per_lesson
        bool is_checkpoint
        int total_lessons
    }

    LESSONS {
        int id PK
        int skill_id FK
        string title
        int difficulty
    }

    EXERCISES {
        int id PK
        int lesson_id FK
        string type
        string prompt
        text correct_answer
        json options
        json word_bank
        json pairs
    }
```

---

## 📦 Setup & Running Locally

### Prerequisites
- Node.js (v18+)
- Python (v3.10+)

### 1. Start Backend (FastAPI)
```bash
cd backend
pip install fastapi uvicorn sqlalchemy python-multipart
python -m app.seed
uvicorn app.main:app --reload --port 8000
```
Backend API will be accessible at: `http://localhost:8000`  
Swagger API Docs available at: `http://localhost:8000/docs`

### 2. Start Frontend (Next.js)
```bash
cd frontend
npm install
npm run dev
```
Frontend Web App will be accessible at: `http://localhost:3000`

---

## 🌐 API Overview

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/auth/register` | Register a new user account with username, email, and password |
| `POST` | `/api/auth/login` | Log in with username/email and password |
| `GET` | `/api/auth/me` | Fetch authenticated user profile via Bearer token |
| `GET` | `/api/users/me` | Fetch current user profile & stats |
| `PUT` | `/api/users/me` | Update daily goal or profile details |
| `GET` | `/api/courses/1/path` | Fetch full learning path with user progress |
| `GET` | `/api/skills/{id}/lessons` | Fetch adaptive lesson exercises for a skill |
| `POST` | `/api/lessons/complete` | Submit score, award XP, update streak |
| `POST` | `/api/users/me/hearts/refill` | Refill hearts with gems |
| `GET` | `/api/leaderboard` | Fetch Emerald League leaderboard rankings |
| `POST` | `/api/users/me/streak/check` | Verify daily streak continuation |
