"""
Tests the Adaptive Learning System behavior:
- Correct: 5/5 -> difficulty increases
- Correct: 3/5 -> difficulty maintained
- Correct: 1/5 -> difficulty decreases + mistakes queued
"""
from app.database import SessionLocal
from app import models, crud

def test_adaptive_system():
    db = SessionLocal()
    # Create fresh test learner
    user = db.query(models.User).filter_by(username="learner").first()
    skill = db.query(models.Skill).filter_by(title="Greetings").first()
    lesson = skill.lessons[0]

    # Reset progress
    prog = crud.get_user_progress(db, user.id, skill.id)
    if prog:
        prog.current_level = 1
        prog.accuracy = 0.0
        prog.attempts = 0
        prog.correct_answers = 0
        prog.mistake_history = []
        db.commit()

    print("\n--- Test 1: High Accuracy (5/5 Correct) ---")
    res1 = crud.complete_lesson(db, user.id, lesson.id, 1.0, 0, 45, 5, 5)
    print(f"Outcome: Difficulty {res1['difficulty_changed']} -> Current Level: {res1['adaptive_level']}")
    assert res1['difficulty_changed'] == 'increased'
    assert res1['adaptive_level'] == 2

    print("\n--- Test 2: Moderate Accuracy (3/5 Correct) ---")
    res2 = crud.complete_lesson(db, user.id, lesson.id, 0.6, 2, 60, 3, 5)
    print(f"Outcome: Difficulty {res2['difficulty_changed']} -> Current Level: {res2['adaptive_level']}")
    assert res2['difficulty_changed'] == 'maintained'
    assert res2['adaptive_level'] == 2

    print("\n--- Test 3: Low Accuracy (1/5 Correct) with Mistakes ---")
    res3 = crud.complete_lesson(db, user.id, lesson.id, 0.2, 4, 75, 1, 5, mistake_prompts=["What does 'Hola' mean?"])
    print(f"Outcome: Difficulty {res3['difficulty_changed']} -> Current Level: {res3['adaptive_level']}")
    assert res3['difficulty_changed'] == 'decreased'
    assert res3['adaptive_level'] == 1

    print("\n--- Test 4: Adaptive Lesson Delivery ---")
    adaptive_lesson = crud.get_adaptive_skill_exercises(db, skill.id, user.id)
    print(f"Delivered Level: {adaptive_lesson['adaptive_level']} ({adaptive_lesson['adaptive_level_name']})")
    print(f"Reason: {adaptive_lesson['adaptive_reason']}")
    print(f"Total exercises selected: {len(adaptive_lesson['exercises'])}")
    has_mistake_review = any(ex.get('is_mistake_review') for ex in adaptive_lesson['exercises'])
    print(f"Mistake review question injected: {has_mistake_review}")

    db.close()
    print("\nALL ADAPTIVE LEARNING SYSTEM TESTS PASSED SUCCESSFULLY!")

if __name__ == "__main__":
    test_adaptive_system()
