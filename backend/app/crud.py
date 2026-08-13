"""
CRUD operations for all models.
"""
from datetime import datetime, date
from typing import List, Optional
from sqlalchemy.orm import Session, joinedload

from . import models, schemas


import hashlib
import os

def hash_password(password: str) -> str:
    salt = "duo_salt_2026"
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()

def verify_password(password: str, hashed: str) -> bool:
    return hash_password(password) == hashed

def get_user(db: Session, user_id: int) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_username(db: Session, username: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.username == username).first()

def get_user_by_email(db: Session, email: str) -> Optional[models.User]:
    return db.query(models.User).filter(models.User.email == email).first()

def register_user(db: Session, reg: schemas.UserRegister) -> models.User:
    today_str = date.today().isoformat()
    db_user = models.User(
        username=reg.username.strip(),
        email=reg.email.strip().lower(),
        password_hash=hash_password(reg.password),
        avatar_url="",
        total_xp=0,
        current_streak=0,
        longest_streak=0,
        last_activity_date=today_str,
        hearts=5,
        gems=500,
        daily_xp_goal=50,
        today_xp=0,
        last_xp_reset_date=today_str,
    )
    db.add(db_user)
    db.flush()

    # Also add user to leaderboard
    lb_user = models.LeaderboardUser(
        username=db_user.username,
        avatar_url="",
        total_xp=0,
        country_flag="🌍",
        current_streak=0,
        is_real_user=True,
        user_id=db_user.id,
    )
    db.add(lb_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, username_or_email: str, password: str) -> Optional[models.User]:
    user = (
        db.query(models.User)
        .filter(
            (models.User.username == username_or_email) |
            (models.User.email == username_or_email.lower())
        )
        .first()
    )
    if not user:
        return None
    if not user.password_hash or verify_password(password, user.password_hash):
        return user
    return None

def create_user(db: Session, user: schemas.UserCreate) -> models.User:
    user_dict = user.model_dump()
    pwd = user_dict.pop("password", "password123")
    db_user = models.User(**user_dict, password_hash=hash_password(pwd))
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user_daily_goal(db: Session, user_id: int, goal: int) -> models.User:
    user = get_user(db, user_id)
    if user:
        user.daily_xp_goal = goal
        db.commit()
        db.refresh(user)
    return user


# ─── Course / Path ───────────────────────────────────────────────────────────

def get_courses(db: Session) -> List[models.Course]:
    return db.query(models.Course).all()

def get_course_path(db: Session, course_id: int, user_id: int):
    """Returns course with units+skills, injecting user progress into each skill."""
    course = (
        db.query(models.Course)
        .options(
            joinedload(models.Course.units)
            .joinedload(models.Unit.skills)
            .joinedload(models.Skill.user_progress)
        )
        .filter(models.Course.id == course_id)
        .first()
    )
    if not course:
        return None

    # Build a dict of progress keyed by skill_id for this user
    progress_map = {
        p.skill_id: p
        for unit in course.units
        for skill in unit.skills
        for p in skill.user_progress
        if p.user_id == user_id
    }

    return course, progress_map


# ─── Lessons & Exercises ─────────────────────────────────────────────────────

def get_lesson(db: Session, lesson_id: int) -> Optional[models.Lesson]:
    return (
        db.query(models.Lesson)
        .options(joinedload(models.Lesson.exercises))
        .filter(models.Lesson.id == lesson_id)
        .first()
    )

def get_skill_lessons(db: Session, skill_id: int, difficulty: int = None) -> List[models.Lesson]:
    q = db.query(models.Lesson).filter(models.Lesson.skill_id == skill_id)
    if difficulty is not None:
        q = q.filter(models.Lesson.difficulty == difficulty)
    return q.order_by(models.Lesson.order_index).all()

def get_exercises_for_lesson(db: Session, lesson_id: int, difficulty: int = None) -> List[models.Exercise]:
    q = db.query(models.Exercise).filter(models.Exercise.lesson_id == lesson_id)
    if difficulty:
        q = q.filter(models.Exercise.difficulty <= difficulty)
    return q.order_by(models.Exercise.order_index).all()


# ─── Progress ────────────────────────────────────────────────────────────────

def get_user_progress(db: Session, user_id: int, skill_id: int) -> Optional[models.UserProgress]:
    return (
        db.query(models.UserProgress)
        .filter(
            models.UserProgress.user_id == user_id,
            models.UserProgress.skill_id == skill_id,
        )
        .first()
    )

def get_all_user_progress(db: Session, user_id: int) -> List[models.UserProgress]:
    return db.query(models.UserProgress).filter(models.UserProgress.user_id == user_id).all()

def upsert_user_progress(
    db: Session,
    user_id: int,
    skill_id: int,
    skill: models.Skill,
    accuracy: float,
    correct: int = 0,
    total: int = 0,
    xp_earned: int = 0,
    mistake_prompts: Optional[List[str]] = None,
) -> tuple:
    prog = get_user_progress(db, user_id, skill_id)
    if not prog:
        prog = models.UserProgress(
            user_id=user_id,
            skill_id=skill_id,
            total_lessons=skill.total_lessons,
            lessons_completed=0,
            crown_level=0,
            is_completed=False,
            last_accuracy=0.0,
            accuracy=0.0,
            attempts=0,
            correct_answers=0,
            current_level=1,
            xp=0,
            mistake_history=[],
        )
        db.add(prog)

    current_completed = prog.lessons_completed or 0
    current_crown = prog.crown_level or 0
    current_lvl = prog.current_level or 1

    prog.lessons_completed = min(current_completed + 1, skill.total_lessons)
    prog.last_accuracy = accuracy
    prog.last_practiced = datetime.utcnow()
    prog.last_practiced_at = prog.last_practiced

    # ── Update Cumulative Stats ──
    prog.attempts = (prog.attempts or 0) + total
    prog.correct_answers = (prog.correct_answers or 0) + correct
    prog.xp = (prog.xp or 0) + xp_earned
    if prog.attempts > 0:
        prog.accuracy = round(prog.correct_answers / prog.attempts, 3)
    else:
        prog.accuracy = accuracy

    # ── Adaptive Level Transition Logic ──
    # Correct: 5/5 or >=80% -> Increase difficulty
    # Correct: 3/5 or 40%-79% -> Maintain difficulty
    # Correct: 1/5 or <40% -> Decrease difficulty + review mistakes
    difficulty_changed = "maintained"
    if accuracy >= 0.8:
        if current_lvl < 3:
            prog.current_level = current_lvl + 1
            difficulty_changed = "increased"
        else:
            prog.current_level = 3
    elif accuracy < 0.4:
        if current_lvl > 1:
            prog.current_level = current_lvl - 1
            difficulty_changed = "decreased"
        else:
            prog.current_level = 1
    else:
        prog.current_level = current_lvl

    # ── Update Mistake History ──
    history = list(prog.mistake_history or [])
    if mistake_prompts:
        for m in mistake_prompts:
            if m and m not in history:
                history.append(m)
    # If lesson was perfect or high accuracy, clear older resolved mistakes
    if accuracy >= 0.8 and history:
        history = history[-2:]  # Keep only recent
    prog.mistake_history = history[-10:]

    # ── Crown logic: every lesson completion raises crown toward 5 ──
    new_crown = min(5, int((prog.lessons_completed / max(prog.total_lessons, 1)) * 5) + 1)
    level_up = new_crown > current_crown
    prog.crown_level = new_crown

    if prog.lessons_completed >= prog.total_lessons:
        prog.is_completed = True
        prog.crown_level = 5

    db.commit()
    db.refresh(prog)
    return prog, level_up, difficulty_changed


# ─── Adaptive Exercise Delivery ──────────────────────────────────────────────

LEVEL_NAMES = {
    1: "Foundation & Mistake Review",
    2: "Balanced Standard",
    3: "Advanced Challenge",
}

def get_adaptive_skill_exercises(db: Session, skill_id: int, user_id: int) -> dict:
    """Selects and tailors exercises adaptively based on the learner's performance level."""
    skill = db.query(models.Skill).filter(models.Skill.id == skill_id).first()
    if not skill:
        return None

    prog = get_user_progress(db, user_id, skill_id)
    user_level = prog.current_level if prog and prog.current_level else 1
    skill_acc = prog.accuracy if prog else 0.0
    mistakes = list(prog.mistake_history or []) if prog else []

    lessons = get_skill_lessons(db, skill_id)
    if not lessons:
        return None

    # Determine default lesson index
    lessons_completed = prog.lessons_completed if prog else 0
    lesson_idx = min(lessons_completed, len(lessons) - 1)
    target_lesson = lessons[lesson_idx]

    # Gather all candidate exercises for this skill
    all_skill_exercises = []
    for l in lessons:
        all_skill_exercises.extend(get_exercises_for_lesson(db, l.id))

    if not all_skill_exercises:
        all_skill_exercises = get_exercises_for_lesson(db, target_lesson.id)

    # Separate by difficulty and mistake relevance
    mistake_exercises = []
    level1_exercises = []
    level2_exercises = []
    level3_exercises = []

    for ex in all_skill_exercises:
        if mistakes and any(m.lower() in ex.prompt.lower() or m.lower() in ex.correct_answer.lower() for m in mistakes):
            mistake_exercises.append(ex)
        if ex.type in ["multiple_choice", "match_pairs"] or ex.difficulty <= 1:
            level1_exercises.append(ex)
        if ex.type in ["multiple_choice", "word_bank", "fill_blank"] or ex.difficulty == 2:
            level2_exercises.append(ex)
        if ex.type in ["type_answer", "word_bank", "fill_blank"] or ex.difficulty >= 2:
            level3_exercises.append(ex)

    chosen_exercises = []
    used_ids = set()

    # 1. If user is Level 1 or has mistakes, inject mistake review questions first
    if user_level == 1 and mistake_exercises:
        for ex in mistake_exercises[:2]:
            if ex.id not in used_ids:
                chosen_exercises.append(ex)
                used_ids.add(ex.id)

    # 2. Select exercises according to adaptive level
    target_pool = level3_exercises if user_level == 3 else (level2_exercises if user_level == 2 else level1_exercises)
    if not target_pool:
        target_pool = all_skill_exercises

    for ex in target_pool:
        if ex.id not in used_ids:
            chosen_exercises.append(ex)
            used_ids.add(ex.id)
        if len(chosen_exercises) >= 5:
            break

    # 3. Fill up to 5 if needed from other pools
    if len(chosen_exercises) < 5:
        for ex in all_skill_exercises:
            if ex.id not in used_ids:
                chosen_exercises.append(ex)
                used_ids.add(ex.id)
            if len(chosen_exercises) >= 5:
                break

    # If still empty, use target lesson exercises
    if not chosen_exercises:
        chosen_exercises = get_exercises_for_lesson(db, target_lesson.id)

    # Build response with adaptive metadata
    adaptive_reason = (
        "Challenging questions loaded due to high accuracy (Level 3)"
        if user_level == 3
        else ("Standard balanced questions (Level 2)" if user_level == 2 else "Foundational questions & mistake review (Level 1)")
    )

    return {
        "lesson_id": target_lesson.id,
        "lesson_title": target_lesson.title,
        "skill_title": skill.title,
        "adaptive_level": user_level,
        "adaptive_level_name": LEVEL_NAMES.get(user_level, "Standard"),
        "adaptive_reason": adaptive_reason,
        "skill_accuracy": skill_acc,
        "total_exercises": len(chosen_exercises),
        "exercises": [
            {
                "id": ex.id,
                "type": ex.type,
                "order_index": i + 1,
                "difficulty": ex.difficulty,
                "prompt": ex.prompt,
                "correct_answer": ex.correct_answer,
                "explanation": ex.explanation,
                "options": ex.options or [],
                "word_bank": ex.word_bank or [],
                "pairs": ex.pairs or [],
                "is_mistake_review": ex in mistake_exercises,
            }
            for i, ex in enumerate(chosen_exercises)
        ],
    }


# ─── Lesson Completion ───────────────────────────────────────────────────────

def complete_lesson(
    db: Session,
    user_id: int,
    lesson_id: int,
    score: float,
    hearts_lost: int,
    time_spent: int,
    correct: int,
    total: int,
    mistake_prompts: Optional[List[str]] = None,
) -> dict:
    """Awards XP, updates streak, records history, and adapts difficulty. Returns summary dict."""
    lesson = get_lesson(db, lesson_id)
    if not lesson:
        return None

    skill = lesson.skill
    user = get_user(db, user_id)
    today_str = date.today().isoformat()

    # ── Reset daily XP if new day ──
    if user.last_xp_reset_date != today_str:
        user.today_xp = 0
        user.last_xp_reset_date = today_str

    # ── XP Calculation ──
    base_xp = skill.xp_per_lesson
    bonus_xp = 0
    if hearts_lost == 0:
        bonus_xp = 5  # Perfect lesson bonus
    xp_earned = base_xp + bonus_xp

    # ── Update user XP ──
    user.total_xp += xp_earned
    user.today_xp += xp_earned
    user.hearts = max(0, user.hearts - hearts_lost)

    # ── Streak logic ──
    streak_extended = False
    if user.last_activity_date != today_str:
        from datetime import timedelta
        yesterday = (date.today() - timedelta(days=1)).isoformat()
        if user.last_activity_date == yesterday or user.current_streak == 0:
            user.current_streak += 1
            streak_extended = True
        else:
            user.current_streak = 1
            streak_extended = True
        user.last_activity_date = today_str
        if user.current_streak > user.longest_streak:
            user.longest_streak = user.current_streak

    # ── Lesson accuracy ──
    accuracy = correct / max(total, 1)

    # ── Update skill progress with Adaptive stats ──
    prog, level_up, diff_change = upsert_user_progress(
        db,
        user_id,
        skill.id,
        skill,
        accuracy=accuracy,
        correct=correct,
        total=total,
        xp_earned=xp_earned,
        mistake_prompts=mistake_prompts,
    )

    # Adaptive feedback message
    if diff_change == "increased":
        adaptive_msg = f"🎯 High score ({correct}/{total})! Adaptive system increased difficulty to Level {prog.current_level} ({LEVEL_NAMES.get(prog.current_level, 'Advanced')})."
    elif diff_change == "decreased":
        adaptive_msg = f"💡 Adaptive system adjusted questions to Level {prog.current_level} to reinforce fundamentals and review mistakes."
    else:
        adaptive_msg = f"✨ Great consistency ({correct}/{total})! Maintained Level {prog.current_level} ({LEVEL_NAMES.get(prog.current_level, 'Balanced')})."

    # ── Record history ──
    history = models.UserLessonHistory(
        user_id=user_id,
        lesson_id=lesson_id,
        score=score,
        hearts_lost=hearts_lost,
        xp_earned=xp_earned,
        time_spent_seconds=time_spent,
    )
    db.add(history)

    # ── Record XP event ──
    xp_event = models.XPEvent(
        user_id=user_id,
        amount=xp_earned,
        reason="lesson_complete",
    )
    db.add(xp_event)

    # ── Update leaderboard entry ──
    lb_entry = (
        db.query(models.LeaderboardUser)
        .filter(models.LeaderboardUser.user_id == user_id)
        .first()
    )
    if lb_entry:
        lb_entry.total_xp = user.total_xp
        lb_entry.current_streak = user.current_streak

    db.commit()
    db.refresh(user)
    db.refresh(prog)

    return {
        "xp_earned": xp_earned,
        "total_xp": user.total_xp,
        "today_xp": user.today_xp,
        "hearts": user.hearts,
        "gems": user.gems,
        "current_streak": user.current_streak,
        "skill_progress": prog,
        "level_up": level_up,
        "is_perfect": hearts_lost == 0,
        "bonus_xp": bonus_xp,
        "adaptive_level": prog.current_level,
        "adaptive_level_name": LEVEL_NAMES.get(prog.current_level, "Standard"),
        "difficulty_changed": diff_change,
        "skill_accuracy": prog.accuracy,
        "adaptive_message": adaptive_msg,
    }


# ─── Hearts ──────────────────────────────────────────────────────────────────

HEART_REFILL_COST = 350

def refill_hearts(db: Session, user_id: int) -> dict:
    user = get_user(db, user_id)
    if user.hearts >= 5:
        return {"hearts": user.hearts, "gems": user.gems, "success": False, "message": "Hearts already full"}
    if user.gems < HEART_REFILL_COST:
        return {"hearts": user.hearts, "gems": user.gems, "success": False, "message": "Not enough gems"}
    user.hearts = 5
    user.gems -= HEART_REFILL_COST
    db.commit()
    db.refresh(user)
    return {"hearts": user.hearts, "gems": user.gems, "success": True, "message": "Hearts refilled!"}


# ─── Leaderboard ─────────────────────────────────────────────────────────────

def get_leaderboard(db: Session, user_id: int, limit: int = 25) -> List[dict]:
    entries = (
        db.query(models.LeaderboardUser)
        .order_by(models.LeaderboardUser.total_xp.desc())
        .limit(limit)
        .all()
    )
    result = []
    for rank, entry in enumerate(entries, 1):
        result.append({
            "rank": rank,
            "username": entry.username,
            "avatar_url": entry.avatar_url,
            "total_xp": entry.total_xp,
            "country_flag": entry.country_flag,
            "current_streak": entry.current_streak,
            "is_me": entry.user_id == user_id,
        })
    return result


# ─── Streak Check ─────────────────────────────────────────────────────────────

def check_streak(db: Session, user_id: int) -> dict:
    user = get_user(db, user_id)
    today_str = date.today().isoformat()
    is_new_day = user.last_activity_date != today_str
    return {
        "current_streak": user.current_streak,
        "is_new_day": is_new_day,
        "streak_extended": False,
    }
