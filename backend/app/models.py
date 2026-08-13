import json
from datetime import datetime
from sqlalchemy import (
    Column, Integer, String, Boolean, Float, Text,
    DateTime, ForeignKey, JSON
)
from sqlalchemy.orm import relationship
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    avatar_url = Column(String, default="")
    password_hash = Column(String, default="")
    created_at = Column(DateTime, default=datetime.utcnow)

    total_xp = Column(Integer, default=0)
    current_streak = Column(Integer, default=0)
    longest_streak = Column(Integer, default=0)
    last_activity_date = Column(String, default="")  # YYYY-MM-DD

    hearts = Column(Integer, default=5)
    gems = Column(Integer, default=500)
    daily_xp_goal = Column(Integer, default=50)
    today_xp = Column(Integer, default=0)
    last_xp_reset_date = Column(String, default="")

    progress = relationship("UserProgress", back_populates="user", cascade="all, delete-orphan")
    lesson_history = relationship("UserLessonHistory", back_populates="user", cascade="all, delete-orphan")
    xp_events = relationship("XPEvent", back_populates="user", cascade="all, delete-orphan")


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    flag_emoji = Column(String, default="🌍")
    description = Column(Text, default="")
    language_code = Column(String, nullable=False)

    units = relationship("Unit", back_populates="course", order_by="Unit.order_index", cascade="all, delete-orphan")


class Unit(Base):
    __tablename__ = "units"

    id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, default="")
    order_index = Column(Integer, nullable=False)
    color = Column(String, default="#58CC02")  # hex color for unit banner
    guidebook_text = Column(Text, default="")

    course = relationship("Course", back_populates="units")
    skills = relationship("Skill", back_populates="unit", order_by="Skill.order_index", cascade="all, delete-orphan")


class Skill(Base):
    __tablename__ = "skills"

    id = Column(Integer, primary_key=True, index=True)
    unit_id = Column(Integer, ForeignKey("units.id"), nullable=False)
    title = Column(String, nullable=False)
    icon_emoji = Column(String, default="⭐")
    order_index = Column(Integer, nullable=False)
    xp_per_lesson = Column(Integer, default=10)
    is_checkpoint = Column(Boolean, default=False)
    total_lessons = Column(Integer, default=3)

    unit = relationship("Unit", back_populates="skills")
    lessons = relationship("Lesson", back_populates="skill", order_by="Lesson.order_index", cascade="all, delete-orphan")
    user_progress = relationship("UserProgress", back_populates="skill", cascade="all, delete-orphan")


class Lesson(Base):
    __tablename__ = "lessons"

    id = Column(Integer, primary_key=True, index=True)
    skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)
    order_index = Column(Integer, nullable=False)
    title = Column(String, nullable=False)
    difficulty = Column(Integer, default=1)  # 1=easy, 2=medium, 3=hard

    skill = relationship("Skill", back_populates="lessons")
    exercises = relationship("Exercise", back_populates="lesson", order_by="Exercise.order_index", cascade="all, delete-orphan")
    history = relationship("UserLessonHistory", back_populates="lesson", cascade="all, delete-orphan")


class Exercise(Base):
    __tablename__ = "exercises"

    id = Column(Integer, primary_key=True, index=True)
    lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=False)
    # Types: multiple_choice, word_bank, match_pairs, fill_blank, type_answer
    type = Column(String, nullable=False)
    order_index = Column(Integer, nullable=False)
    difficulty = Column(Integer, default=1)

    # Common fields
    prompt = Column(Text, nullable=False)
    correct_answer = Column(Text, nullable=False)
    explanation = Column(Text, default="")

    # JSON fields for structured data
    options = Column(JSON, default=list)      # For multiple_choice: ["opt1", "opt2", ...]
    word_bank = Column(JSON, default=list)    # For word_bank: ["word1", "word2", ...]
    pairs = Column(JSON, default=list)        # For match_pairs: [{"left":"a","right":"b"}, ...]

    lesson = relationship("Lesson", back_populates="exercises")


class UserProgress(Base):
    __tablename__ = "user_progress"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    skill_id = Column(Integer, ForeignKey("skills.id"), nullable=False)

    lessons_completed = Column(Integer, default=0)
    total_lessons = Column(Integer, default=3)
    crown_level = Column(Integer, default=0)   # 0-5
    is_completed = Column(Boolean, default=False)
    
    # ─── Adaptive Learning System Fields ───
    xp = Column(Integer, default=0)
    accuracy = Column(Float, default=0.0)             # Cumulative accuracy: correct_answers / attempts
    attempts = Column(Integer, default=0)             # Total questions attempted in this skill
    correct_answers = Column(Integer, default=0)      # Total questions answered correctly
    current_level = Column(Integer, default=1)        # 1=Easy/Reinforce, 2=Medium/Balanced, 3=Hard/Challenge
    last_practiced = Column(DateTime, default=datetime.utcnow)
    last_accuracy = Column(Float, default=0.0)        # Accuracy in the most recent lesson
    mistake_history = Column(JSON, default=list)      # List of recent mistake prompts for review
    last_practiced_at = Column(DateTime, nullable=True)

    user = relationship("User", back_populates="progress")
    skill = relationship("Skill", back_populates="user_progress")


class UserLessonHistory(Base):
    __tablename__ = "user_lesson_history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    lesson_id = Column(Integer, ForeignKey("lessons.id"), nullable=False)

    completed_at = Column(DateTime, default=datetime.utcnow)
    score = Column(Float, default=0.0)       # 0.0 - 1.0
    hearts_lost = Column(Integer, default=0)
    xp_earned = Column(Integer, default=0)
    time_spent_seconds = Column(Integer, default=0)

    user = relationship("User", back_populates="lesson_history")
    lesson = relationship("Lesson", back_populates="history")


class XPEvent(Base):
    __tablename__ = "xp_events"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    amount = Column(Integer, nullable=False)
    reason = Column(String, default="lesson_complete")
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="xp_events")


class LeaderboardUser(Base):
    __tablename__ = "leaderboard_users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    avatar_url = Column(String, default="")
    total_xp = Column(Integer, default=0)
    country_flag = Column(String, default="🌍")
    current_streak = Column(Integer, default=0)
    is_real_user = Column(Boolean, default=False)  # True for the main user
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=True)
