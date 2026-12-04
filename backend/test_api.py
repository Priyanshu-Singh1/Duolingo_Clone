"""
Backend test suite to verify all endpoints, gamification mechanics, and adaptive difficulty.
"""
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal, Base, engine
from app import models, crud

client = TestClient(app)

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

def test_metrics():
    res = client.get("/metrics")
    assert res.status_code == 200

def test_get_me():
    res = client.get("/api/users/me")
    assert res.status_code == 200
    data = res.json()
    assert data["username"] == "learner"
    assert data["hearts"] >= 0
    assert "total_xp" in data
    assert "current_streak" in data

def test_get_course_path():
    res = client.get("/api/courses/1/path")
    assert res.status_code == 200
    data = res.json()
    assert data["name"] == "Spanish"
    assert len(data["units"]) >= 3
    unit1 = data["units"][0]
    assert len(unit1["skills"]) >= 3
    # Check that skill 1 is unlocked
    assert unit1["skills"][0]["is_locked"] is False

def test_get_skill_lessons():
    res = client.get("/api/skills/1/lessons")
    assert res.status_code == 200
    data = res.json()
    assert "exercises" in data
    assert len(data["exercises"]) > 0
    assert "adaptive_difficulty" in data

def test_lesson_completion_and_adaptive_xp():
    # 1. Complete lesson with perfect score (hearts_lost = 0)
    req = {
        "lesson_id": 1,
        "score": 1.0,
        "hearts_lost": 0,
        "time_spent_seconds": 45,
        "correct_answers": 5,
        "total_questions": 5,
    }
    res = client.post("/api/lessons/complete", json=req)
    assert res.status_code == 200
    data = res.json()
    assert data["is_perfect"] is True
    assert data["bonus_xp"] == 5
    assert data["xp_earned"] >= 15
    assert data["skill_progress"]["last_accuracy"] == 1.0

def test_leaderboard():
    res = client.get("/api/leaderboard")
    assert res.status_code == 200
    data = res.json()
    assert len(data) >= 10
    # Ranks are sorted in descending order of XP
    for i in range(len(data) - 1):
        assert data[i]["total_xp"] >= data[i + 1]["total_xp"]

def test_streak_check():
    res = client.post("/api/users/me/streak/check")
    assert res.status_code == 200
    data = res.json()
    assert "current_streak" in data

if __name__ == "__main__":
    test_health()
    test_get_me()
    test_get_course_path()
    test_get_skill_lessons()
    test_lesson_completion_and_adaptive_xp()
    test_leaderboard()
    test_streak_check()
    print("ALL BACKEND TESTS PASSED!")
