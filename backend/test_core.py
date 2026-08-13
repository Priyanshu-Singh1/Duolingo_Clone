"""
Direct verification of CRUD functions, auth logic, adaptive difficulty, and models.
"""
from app.database import SessionLocal
from app import crud, models, schemas

def test_backend_and_auth():
    db = SessionLocal()
    try:
        # 1. Test Seeded User & Password Verification
        user = crud.get_user(db, 1)
        assert user is not None, "User 1 not found"
        assert user.username == "learner"
        auth_ok = crud.authenticate_user(db, "learner", "password123")
        assert auth_ok is not None, "Authentication for seeded user failed"
        print(f"[OK] Seeded user authenticated: {user.username}")

        # 2. Test User Registration
        test_username = "new_polyglot"
        test_email = "new@duolingo.com"
        old_u = crud.get_user_by_username(db, test_username)
        if old_u:
            db.query(models.LeaderboardUser).filter(models.LeaderboardUser.user_id == old_u.id).delete()
            db.query(models.UserProgress).filter(models.UserProgress.user_id == old_u.id).delete()
            db.query(models.UserLessonHistory).filter(models.UserLessonHistory.user_id == old_u.id).delete()
            db.query(models.XPEvent).filter(models.XPEvent.user_id == old_u.id).delete()
            db.delete(old_u)
            db.commit()

        new_user = crud.register_user(
            db,
            schemas.UserRegister(
                username=test_username,
                email=test_email,
                password="mypassword",
            ),
        )
        assert new_user.id is not None
        assert new_user.hearts == 5
        assert new_user.gems == 500
        print(f"[OK] User registered successfully: {new_user.username} (ID: {new_user.id})")

        # 3. Test New User Login
        logged_in = crud.authenticate_user(db, test_username, "mypassword")
        assert logged_in is not None
        assert logged_in.id == new_user.id
        print(f"[OK] New user authenticated: {logged_in.username}")

        # 4. Test Course & Path for new user
        course, progress_map = crud.get_course_path(db, 1, new_user.id)
        assert course is not None
        assert len(course.units) == 3
        print(f"[OK] Course path loaded for new user: {course.name}")

        # 5. Test Lesson Completion & Adaptive Difficulty
        res = crud.complete_lesson(
            db=db,
            user_id=new_user.id,
            lesson_id=1,
            score=1.0,
            hearts_lost=0,
            time_spent=35,
            correct=5,
            total=5,
        )
        assert res["is_perfect"] is True
        assert res["bonus_xp"] == 5
        assert res["xp_earned"] >= 15
        print(f"[OK] New user lesson completion passed! XP: {res['xp_earned']}")

        print("\nALL BACKEND & AUTH TESTS PASSED SUCCESSFULLY!")
    finally:
        db.close()

if __name__ == "__main__":
    test_backend_and_auth()
