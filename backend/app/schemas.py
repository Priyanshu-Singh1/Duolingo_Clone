from datetime import datetime
from typing import Any, Dict, List, Optional
from pydantic import BaseModel


# ─── User ────────────────────────────────────────────────────────────────────

class UserBase(BaseModel):
    username: str
    email: str
    avatar_url: Optional[str] = ""

class UserCreate(UserBase):
    password: Optional[str] = "password123"

class UserRegister(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username_or_email: str
    password: str

class AuthResponse(BaseModel):
    token: str
    user: "UserOut"

class UserUpdate(BaseModel):
    daily_xp_goal: Optional[int] = None
    avatar_url: Optional[str] = None

class UserOut(UserBase):
    id: int
    total_xp: int
    current_streak: int
    longest_streak: int
    last_activity_date: str
    hearts: int
    gems: int
    daily_xp_goal: int
    today_xp: int
    created_at: datetime

    class Config:
        from_attributes = True


# ─── Exercise ────────────────────────────────────────────────────────────────

class ExerciseOut(BaseModel):
    id: int
    type: str
    order_index: int
    difficulty: int
    prompt: str
    correct_answer: str
    explanation: str
    options: List[str]
    word_bank: List[str]
    pairs: List[Dict[str, str]]

    class Config:
        from_attributes = True


# ─── Lesson ──────────────────────────────────────────────────────────────────

class LessonOut(BaseModel):
    id: int
    skill_id: int
    order_index: int
    title: str
    difficulty: int
    exercises: List[ExerciseOut] = []

    class Config:
        from_attributes = True


# ─── Skill ───────────────────────────────────────────────────────────────────

class SkillProgressOut(BaseModel):
    skill_id: int
    lessons_completed: int
    total_lessons: int
    crown_level: int
    is_completed: bool
    last_accuracy: float
    accuracy: float = 0.0
    attempts: int = 0
    correct_answers: int = 0
    current_level: int = 1
    xp: int = 0

    class Config:
        from_attributes = True

class SkillOut(BaseModel):
    id: int
    title: str
    icon_emoji: str
    order_index: int
    xp_per_lesson: int
    is_checkpoint: bool
    total_lessons: int
    progress: Optional[SkillProgressOut] = None

    class Config:
        from_attributes = True


# ─── Unit ────────────────────────────────────────────────────────────────────

class UnitOut(BaseModel):
    id: int
    title: str
    description: str
    order_index: int
    color: str
    guidebook_text: str
    skills: List[SkillOut] = []

    class Config:
        from_attributes = True


# ─── Course ──────────────────────────────────────────────────────────────────

class CourseOut(BaseModel):
    id: int
    name: str
    flag_emoji: str
    description: str
    language_code: str
    units: List[UnitOut] = []

    class Config:
        from_attributes = True


# ─── Lesson Completion ───────────────────────────────────────────────────────

class LessonCompleteRequest(BaseModel):
    lesson_id: int
    score: float         # 0.0 – 1.0
    hearts_lost: int
    time_spent_seconds: int
    correct_answers: int
    total_questions: int
    mistake_prompts: Optional[List[str]] = None

class LessonCompleteResponse(BaseModel):
    xp_earned: int
    total_xp: int
    today_xp: int
    hearts: int
    gems: int
    current_streak: int
    skill_progress: SkillProgressOut
    level_up: bool
    is_perfect: bool
    bonus_xp: int
    adaptive_level: int = 1
    adaptive_level_name: str = "Standard"
    difficulty_changed: str = "maintained"  # "increased", "maintained", "decreased"
    skill_accuracy: float = 0.0
    adaptive_message: str = ""


# ─── Hearts ──────────────────────────────────────────────────────────────────

class HeartsRefillResponse(BaseModel):
    hearts: int
    gems: int
    success: bool
    message: str


# ─── Leaderboard ─────────────────────────────────────────────────────────────

class LeaderboardEntry(BaseModel):
    rank: int
    username: str
    avatar_url: str
    total_xp: int
    country_flag: str
    current_streak: int
    is_me: bool

    class Config:
        from_attributes = True


# ─── XP Event ────────────────────────────────────────────────────────────────

class XPEventOut(BaseModel):
    id: int
    amount: int
    reason: str
    created_at: datetime

    class Config:
        from_attributes = True


# ─── Streak ──────────────────────────────────────────────────────────────────

class StreakCheckResponse(BaseModel):
    current_streak: int
    is_new_day: bool
    streak_extended: bool
