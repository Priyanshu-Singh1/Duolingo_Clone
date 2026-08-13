"""
FastAPI routers — all API endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/api")

# ─── Default user ID (simplified auth — single learner) ───────────────────────
from fastapi import Header
from typing import Optional

DEFAULT_USER_ID = 1

def get_current_user_id(authorization: Optional[str] = Header(default=None), db: Session = Depends(get_db)) -> int:
    if authorization and authorization.startswith("Bearer "):
        token = authorization.split(" ")[1]
        try:
            uid = int(token)
            # Verify user exists in database, otherwise fallback to default
            user = crud.get_user(db, uid)
            if user:
                return uid
        except (ValueError, Exception):
            pass
    return DEFAULT_USER_ID

# ─── Auth ────────────────────────────────────────────────────────────────────

@router.post("/auth/register", response_model=schemas.AuthResponse)
def register(req: schemas.UserRegister, db: Session = Depends(get_db)):
    if len(req.username.strip()) < 3:
        raise HTTPException(status_code=400, detail="Username must be at least 3 characters")
    if "@" not in req.email:
        raise HTTPException(status_code=400, detail="Please provide a valid email address")
    if len(req.password) < 4:
        raise HTTPException(status_code=400, detail="Password must be at least 4 characters")

    existing_user = crud.get_user_by_username(db, req.username.strip())
    if existing_user:
        raise HTTPException(status_code=400, detail="Username is already taken")

    existing_email = crud.get_user_by_email(db, req.email.strip().lower())
    if existing_email:
        raise HTTPException(status_code=400, detail="Email is already registered")

    user = crud.register_user(db, req)
    return {"token": str(user.id), "user": user}

@router.post("/auth/login", response_model=schemas.AuthResponse)
def login(req: schemas.UserLogin, db: Session = Depends(get_db)):
    user = crud.authenticate_user(db, req.username_or_email.strip(), req.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username/email or password")
    return {"token": str(user.id), "user": user}

@router.get("/auth/me", response_model=schemas.UserOut)
def get_auth_me(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# ─── Users ───────────────────────────────────────────────────────────────────

@router.get("/users/me", response_model=schemas.UserOut)
def get_me(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/users/me", response_model=schemas.UserOut)
def update_me(update: schemas.UserUpdate, user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if update.daily_xp_goal is not None:
        user.daily_xp_goal = update.daily_xp_goal
    if update.avatar_url is not None:
        user.avatar_url = update.avatar_url
    db.commit()
    db.refresh(user)
    return user


# ─── Courses & Learning Path ──────────────────────────────────────────────────

@router.get("/courses", response_model=List[schemas.CourseOut])
def get_courses(db: Session = Depends(get_db)):
    return crud.get_courses(db)


@router.get("/courses/{course_id}/path")
def get_course_path(course_id: int, user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    result = crud.get_course_path(db, course_id, user_id)
    if not result:
        raise HTTPException(status_code=404, detail="Course not found")

    course, progress_map = result

    # Build serializable response with progress embedded
    units_data = []
    prev_skill_completed = True  # First skill is always unlocked

    for unit in course.units:
        skills_data = []
        for skill in unit.skills:
            prog = progress_map.get(skill.id)
            is_locked = not prev_skill_completed

            skill_data = {
                "id": skill.id,
                "title": skill.title,
                "icon_emoji": skill.icon_emoji,
                "order_index": skill.order_index,
                "xp_per_lesson": skill.xp_per_lesson,
                "is_checkpoint": skill.is_checkpoint,
                "total_lessons": skill.total_lessons,
                "is_locked": is_locked,
                "progress": {
                    "lessons_completed": prog.lessons_completed if prog else 0,
                    "total_lessons": prog.total_lessons if prog else skill.total_lessons,
                    "crown_level": prog.crown_level if prog else 0,
                    "is_completed": prog.is_completed if prog else False,
                    "last_accuracy": prog.last_accuracy if prog else 0.0,
                    "accuracy": prog.accuracy if prog else 0.0,
                    "attempts": prog.attempts if prog else 0,
                    "correct_answers": prog.correct_answers if prog else 0,
                    "current_level": prog.current_level if prog else 1,
                    "xp": prog.xp if prog else 0,
                } if prog else {
                    "lessons_completed": 0,
                    "total_lessons": skill.total_lessons,
                    "crown_level": 0,
                    "is_completed": False,
                    "last_accuracy": 0.0,
                    "accuracy": 0.0,
                    "attempts": 0,
                    "correct_answers": 0,
                    "current_level": 1,
                    "xp": 0,
                },
            }
            skills_data.append(skill_data)

            # Unlock next skill only if this one has been started (crown > 0)
            if prog and prog.crown_level > 0:
                prev_skill_completed = True
            elif not prog:
                prev_skill_completed = False
            else:
                prev_skill_completed = prog.crown_level > 0

        units_data.append({
            "id": unit.id,
            "title": unit.title,
            "description": unit.description,
            "order_index": unit.order_index,
            "color": unit.color,
            "guidebook_text": unit.guidebook_text,
            "skills": skills_data,
        })

    return {
        "id": course.id,
        "name": course.name,
        "flag_emoji": course.flag_emoji,
        "description": course.description,
        "language_code": course.language_code,
        "units": units_data,
    }


# ─── Lessons & Exercises ──────────────────────────────────────────────────────

@router.get("/skills/{skill_id}/lessons")
def get_skill_lessons(skill_id: int, user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    """Returns adaptive tailored exercises for a skill based on user performance."""
    result = crud.get_adaptive_skill_exercises(db, skill_id, user_id)
    if not result:
        raise HTTPException(status_code=404, detail="Skill or lessons not found")
    return result


@router.get("/lessons/{lesson_id}")
def get_lesson(lesson_id: int, db: Session = Depends(get_db)):
    lesson = crud.get_lesson(db, lesson_id)
    if not lesson:
        raise HTTPException(status_code=404, detail="Lesson not found")
    exercises = crud.get_exercises_for_lesson(db, lesson_id)
    return {
        "lesson_id": lesson.id,
        "lesson_title": lesson.title,
        "skill_id": lesson.skill_id,
        "exercises": [
            {
                "id": ex.id,
                "type": ex.type,
                "order_index": ex.order_index,
                "difficulty": ex.difficulty,
                "prompt": ex.prompt,
                "correct_answer": ex.correct_answer,
                "explanation": ex.explanation,
                "options": ex.options or [],
                "word_bank": ex.word_bank or [],
                "pairs": ex.pairs or [],
            }
            for ex in exercises
        ],
    }


# ─── Lesson Completion ────────────────────────────────────────────────────────

@router.post("/lessons/complete", response_model=schemas.LessonCompleteResponse)
def complete_lesson(
    req: schemas.LessonCompleteRequest,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db),
):
    result = crud.complete_lesson(
        db=db,
        user_id=user_id,
        lesson_id=req.lesson_id,
        score=req.score,
        hearts_lost=req.hearts_lost,
        time_spent=req.time_spent_seconds,
        correct=req.correct_answers,
        total=req.total_questions,
        mistake_prompts=req.mistake_prompts,
    )
    if not result:
        raise HTTPException(status_code=404, detail="Lesson not found")

    prog = result["skill_progress"]
    return {
        "xp_earned": result["xp_earned"],
        "total_xp": result["total_xp"],
        "today_xp": result["today_xp"],
        "hearts": result["hearts"],
        "gems": result["gems"],
        "current_streak": result["current_streak"],
        "skill_progress": {
            "skill_id": prog.skill_id,
            "lessons_completed": prog.lessons_completed,
            "total_lessons": prog.total_lessons,
            "crown_level": prog.crown_level,
            "is_completed": prog.is_completed,
            "last_accuracy": prog.last_accuracy,
            "accuracy": prog.accuracy,
            "attempts": prog.attempts,
            "correct_answers": prog.correct_answers,
            "current_level": prog.current_level,
            "xp": prog.xp,
        },
        "level_up": result["level_up"],
        "is_perfect": result["is_perfect"],
        "bonus_xp": result["bonus_xp"],
        "adaptive_level": result["adaptive_level"],
        "adaptive_level_name": result["adaptive_level_name"],
        "difficulty_changed": result["difficulty_changed"],
        "skill_accuracy": result["skill_accuracy"],
        "adaptive_message": result["adaptive_message"],
    }


# ─── Hearts ───────────────────────────────────────────────────────────────────

@router.post("/users/me/hearts/refill", response_model=schemas.HeartsRefillResponse)
def refill_hearts(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    return crud.refill_hearts(db, user_id)


# ─── Progress ─────────────────────────────────────────────────────────────────

@router.get("/users/me/progress")
def get_progress(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    progress = crud.get_all_user_progress(db, user_id)
    return [
        {
            "skill_id": p.skill_id,
            "lessons_completed": p.lessons_completed,
            "total_lessons": p.total_lessons,
            "crown_level": p.crown_level,
            "is_completed": p.is_completed,
            "last_accuracy": p.last_accuracy,
            "last_practiced_at": p.last_practiced_at,
        }
        for p in progress
    ]


# ─── Leaderboard ──────────────────────────────────────────────────────────────

@router.get("/leaderboard", response_model=List[schemas.LeaderboardEntry])
def get_leaderboard(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    return crud.get_leaderboard(db, user_id)


# ─── Streak ──────────────────────────────────────────────────────────────────

@router.post("/users/me/streak/check", response_model=schemas.StreakCheckResponse)
def check_streak(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    return crud.check_streak(db, user_id)


# ─── XP Events ───────────────────────────────────────────────────────────────

@router.get("/users/me/xp-events", response_model=List[schemas.XPEventOut])
def get_xp_events(user_id: int = Depends(get_current_user_id), db: Session = Depends(get_db)):
    from ..models import XPEvent
    events = (
        db.query(XPEvent)
        .filter(XPEvent.user_id == user_id)
        .order_by(XPEvent.created_at.desc())
        .limit(20)
        .all()
    )
    return events
