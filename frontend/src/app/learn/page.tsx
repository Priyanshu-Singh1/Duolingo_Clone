'use client';

import React, { useState, useEffect, useCallback, Suspense } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';
import {
  getSkillLesson,
  completeLesson,
  Exercise,
  LessonData,
  CompleteLessonResponse,
} from '@/lib/api';
import { useUser } from '@/context/UserContext';
import { sounds } from '@/lib/sound';

import { ExerciseMultipleChoice } from '@/components/lesson/ExerciseMultipleChoice';
import { ExerciseWordBank } from '@/components/lesson/ExerciseWordBank';
import { ExerciseMatchPairs } from '@/components/lesson/ExerciseMatchPairs';
import { ExerciseFillBlank } from '@/components/lesson/ExerciseFillBlank';
import { ExerciseTypeAnswer } from '@/components/lesson/ExerciseTypeAnswer';
import { FeedbackBar } from '@/components/lesson/FeedbackBar';
import { LessonCompleteModal } from '@/components/lesson/LessonCompleteModal';
import { OutOfHeartsModal } from '@/components/lesson/OutOfHeartsModal';
import { QuitLessonModal } from '@/components/lesson/QuitLessonModal';

function normalizeAnswer(str: string): string {
  return str
    .toLowerCase()
    .trim()
    .replace(/[¿¡?!.,;:"]/g, '')
    .replace(/\s+/g, ' ');
}

function LessonContent() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const skillIdParam = searchParams.get('skill');
  const skillId = skillIdParam ? parseInt(skillIdParam, 10) : 1;

  const { user, refreshUser, refillUserHearts } = useUser();

  const [lessonData, setLessonData] = useState<LessonData | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // Lesson Execution State
  const [currentIndex, setCurrentIndex] = useState(0);
  const [hearts, setHearts] = useState(user?.hearts ?? 5);
  const [heartsLost, setHeartsLost] = useState(0);
  const [correctCount, setCorrectCount] = useState(0);
  const [mistakePrompts, setMistakePrompts] = useState<string[]>([]);
  const [startTime] = useState<number>(Date.now());

  // Current Question State
  const [selectedMCAnswer, setSelectedMCAnswer] = useState('');
  const [wordBankAnswer, setWordBankAnswer] = useState('');
  const [pairsCompleted, setPairsCompleted] = useState(false);
  const [fillBlankAnswer, setFillBlankAnswer] = useState('');
  const [typedAnswer, setTypedAnswer] = useState('');

  // Checking & Feedback State
  const [isChecked, setIsChecked] = useState(false);
  const [isCorrect, setIsCorrect] = useState<boolean | null>(null);
  const [heartShake, setHeartShake] = useState(false);

  // Modals
  const [isCompleteModalOpen, setIsCompleteModalOpen] = useState(false);
  const [completionResult, setCompletionResult] = useState<CompleteLessonResponse | null>(null);
  const [isOutOfHeartsOpen, setIsOutOfHeartsOpen] = useState(false);
  const [isQuitModalOpen, setIsQuitModalOpen] = useState(false);

  // Fetch lesson data
  useEffect(() => {
    async function loadLesson() {
      setLoading(true);
      try {
        const data = await getSkillLesson(skillId);
        setLessonData(data);
        if (user) {
          setHearts(user.hearts);
        }
      } catch (err: unknown) {
        console.error('Failed to load lesson:', err);
        setError(err instanceof Error ? err.message : 'Failed to load lesson exercises');
      } finally {
        setLoading(false);
      }
    }
    loadLesson();
  }, [skillId, user]);

  const currentExercise: Exercise | undefined = lessonData?.exercises[currentIndex];

  // Helper to determine if Check button should be enabled
  const canCheck = useCallback((): boolean => {
    if (!currentExercise || isChecked) return false;
    switch (currentExercise.type) {
      case 'multiple_choice':
        return selectedMCAnswer.length > 0;
      case 'word_bank':
        return wordBankAnswer.trim().length > 0;
      case 'match_pairs':
        return pairsCompleted;
      case 'fill_blank':
        return fillBlankAnswer.trim().length > 0;
      case 'type_answer':
        return typedAnswer.trim().length > 0;
      default:
        return false;
    }
  }, [
    currentExercise,
    isChecked,
    selectedMCAnswer,
    wordBankAnswer,
    pairsCompleted,
    fillBlankAnswer,
    typedAnswer,
  ]);

  // Handle checking user answer
  const handleCheck = () => {
    if (!currentExercise || !canCheck()) return;

    let correct = false;
    const target = normalizeAnswer(currentExercise.correct_answer);

    switch (currentExercise.type) {
      case 'multiple_choice':
        correct = normalizeAnswer(selectedMCAnswer) === target;
        break;
      case 'word_bank':
        correct = normalizeAnswer(wordBankAnswer) === target;
        break;
      case 'match_pairs':
        correct = pairsCompleted;
        break;
      case 'fill_blank':
        correct = normalizeAnswer(fillBlankAnswer) === target;
        break;
      case 'type_answer':
        correct = normalizeAnswer(typedAnswer) === target;
        break;
    }

    setIsChecked(true);
    setIsCorrect(correct);

    if (correct) {
      sounds.playCorrect();
      setCorrectCount((prev) => prev + 1);
    } else {
      sounds.playIncorrect();
      const newHearts = Math.max(0, hearts - 1);
      setHearts(newHearts);
      setHeartsLost((prev) => prev + 1);
      setHeartShake(true);
      if (currentExercise.prompt) {
        setMistakePrompts((prev) => [...prev, currentExercise.prompt]);
      }
      setTimeout(() => setHeartShake(false), 500);

      if (newHearts <= 0) {
        setTimeout(() => setIsOutOfHeartsOpen(true), 600);
      }
    }
  };

  // Move to next exercise or finish
  const handleContinue = async () => {
    if (!lessonData) return;

    // Reset current question inputs
    setSelectedMCAnswer('');
    setWordBankAnswer('');
    setPairsCompleted(false);
    setFillBlankAnswer('');
    setTypedAnswer('');
    setIsChecked(false);
    setIsCorrect(null);

    const nextIndex = currentIndex + 1;

    if (nextIndex < lessonData.exercises.length) {
      setCurrentIndex(nextIndex);
    } else {
      // Completed all exercises!
      const timeSpent = Math.round((Date.now() - startTime) / 1000);
      const totalQ = lessonData.exercises.length;
      const score = correctCount / totalQ;

      try {
        const result = await completeLesson({
          lesson_id: lessonData.lesson_id,
          score,
          hearts_lost: heartsLost,
          time_spent_seconds: timeSpent,
          correct_answers: correctCount,
          total_questions: totalQ,
          mistake_prompts: mistakePrompts,
        });
        setCompletionResult(result);
        setIsCompleteModalOpen(true);
        refreshUser();
      } catch (err) {
        console.error('Failed to complete lesson on backend:', err);
        // Fallback result
        setCompletionResult({
          xp_earned: 15,
          total_xp: (user?.total_xp ?? 0) + 15,
          today_xp: (user?.today_xp ?? 0) + 15,
          hearts: hearts,
          gems: user?.gems ?? 500,
          current_streak: (user?.current_streak ?? 0) + 1,
          skill_progress: {
            lessons_completed: 1,
            total_lessons: 3,
            crown_level: 1,
            is_completed: false,
            last_accuracy: score,
            accuracy: score,
            current_level: score >= 0.8 ? 2 : 1,
          },
          level_up: false,
          is_perfect: heartsLost === 0,
          bonus_xp: heartsLost === 0 ? 5 : 0,
          adaptive_level: score >= 0.8 ? 2 : 1,
          adaptive_level_name: score >= 0.8 ? 'Balanced Standard' : 'Foundation & Mistake Review',
          difficulty_changed: score >= 0.8 ? 'increased' : 'maintained',
          adaptive_message: score >= 0.8 ? 'Difficulty increased to next level!' : 'Great practice session!',
        });
        setIsCompleteModalOpen(true);
      }
    }
  };

  const handleRefillInLesson = async () => {
    const res = await refillUserHearts();
    if (res.success) {
      sounds.playCorrect();
      setHearts(5);
      setIsOutOfHeartsOpen(false);
    }
  };

  if (loading) {
    return (
      <div className="lesson-container" style={{ alignItems: 'center', justifyContent: 'center' }}>
        <div className="loading-spinner" />
        <div style={{ fontWeight: 800, color: 'var(--wolf)', marginTop: '16px' }}>
          Loading your personalized adaptive lesson...
        </div>
      </div>
    );
  }

  if (error || !lessonData || !currentExercise) {
    return (
      <div className="lesson-container" style={{ alignItems: 'center', justifyContent: 'center', padding: '24px' }}>
        <div style={{ fontSize: '48px', marginBottom: '16px' }}>⚠️</div>
        <h2 style={{ fontSize: '24px', fontWeight: 900, marginBottom: '8px' }}>Unable to load lesson</h2>
        <p style={{ color: 'var(--wolf)', marginBottom: '24px' }}>{error || 'No exercises found.'}</p>
        <button className="btn btn-green" onClick={() => router.push('/')}>
          Return to Learning Path
        </button>
      </div>
    );
  }

  const progressPercent = Math.round((currentIndex / lessonData.exercises.length) * 100);
  const adaptiveLvl = lessonData.adaptive_level ?? 1;

  return (
    <div className="lesson-container">
      {/* ── Top Header ── */}
      <header className="lesson-header">
        <button
          className="lesson-close-btn"
          onClick={() => {
            sounds.playClick();
            setIsQuitModalOpen(true);
          }}
          title="Exit lesson"
        >
          ✕
        </button>

        <div className="lesson-progress-bar">
          <div
            className="lesson-progress-fill"
            style={{ width: `${progressPercent}%` }}
          />
        </div>

        {/* Hearts display */}
        <div className={`lesson-hearts ${heartShake ? 'shake' : ''}`}>
          {[1, 2, 3, 4, 5].map((num) => (
            <span
              key={num}
              className={`lesson-heart ${num <= hearts ? '' : 'lost'}`}
            >
              ❤️
            </span>
          ))}
        </div>
      </header>

      {/* ── Adaptive System Pill Banner ── */}
      <div
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          padding: '6px 16px',
          background: adaptiveLvl === 3 ? 'var(--purple-light, #F3E8FF)' : adaptiveLvl === 2 ? 'var(--blue-light)' : 'var(--green-pale)',
          border: `1.5px solid ${adaptiveLvl === 3 ? 'var(--purple)' : adaptiveLvl === 2 ? 'var(--blue)' : 'var(--green)'}`,
          borderRadius: '20px',
          margin: '0 auto 12px auto',
          maxWidth: '560px',
          width: '92%',
          fontSize: '12px',
          fontWeight: 800,
          color: adaptiveLvl === 3 ? 'var(--purple-dark)' : adaptiveLvl === 2 ? 'var(--blue-dark)' : 'var(--green-dark)',
        }}
      >
        <span>
          {adaptiveLvl === 3 ? '🟣' : adaptiveLvl === 2 ? '🔵' : '🟢'} Adaptive Level {adaptiveLvl}: {lessonData.adaptive_level_name ?? (adaptiveLvl === 3 ? 'Advanced Challenge' : adaptiveLvl === 2 ? 'Balanced' : 'Foundation')}
        </span>
        {currentExercise.is_mistake_review && (
          <span style={{ background: 'var(--orange-light, #FFF2DD)', color: 'var(--orange-dark, #C27000)', padding: '2px 8px', borderRadius: '10px', fontSize: '11px', border: '1px solid var(--orange)' }}>
            🔄 Mistake Review
          </span>
        )}
      </div>

      {/* ── Exercise Area ── */}
      <main className="exercise-area">
        {currentExercise.type === 'multiple_choice' && (
          <ExerciseMultipleChoice
            exercise={currentExercise}
            selectedAnswer={selectedMCAnswer}
            onSelectAnswer={setSelectedMCAnswer}
            isChecked={isChecked}
            isCorrect={isCorrect}
          />
        )}

        {currentExercise.type === 'word_bank' && (
          <ExerciseWordBank
            exercise={currentExercise}
            onUpdateAnswer={setWordBankAnswer}
            isChecked={isChecked}
            isCorrect={isCorrect}
          />
        )}

        {currentExercise.type === 'match_pairs' && (
          <ExerciseMatchPairs
            exercise={currentExercise}
            onPairsComplete={setPairsCompleted}
          />
        )}

        {currentExercise.type === 'fill_blank' && (
          <ExerciseFillBlank
            exercise={currentExercise}
            inputAnswer={fillBlankAnswer}
            onInputChange={setFillBlankAnswer}
            isChecked={isChecked}
            isCorrect={isCorrect}
          />
        )}

        {currentExercise.type === 'type_answer' && (
          <ExerciseTypeAnswer
            exercise={currentExercise}
            typedAnswer={typedAnswer}
            onTypedChange={setTypedAnswer}
            isChecked={isChecked}
            isCorrect={isCorrect}
          />
        )}
      </main>

      {/* ── Bottom Check Button Footer (hidden when feedback bar active) ── */}
      {!isChecked && (
        <footer className="lesson-footer">
          <button
            type="button"
            className={`check-btn ${canCheck() ? 'enabled' : 'disabled'}`}
            onClick={handleCheck}
            disabled={!canCheck()}
          >
            Check Answer
          </button>
        </footer>
      )}

      {/* ── Slide-up Feedback Bar ── */}
      {isChecked && isCorrect !== null && (
        <FeedbackBar
          isCorrect={isCorrect}
          correctAnswer={currentExercise.correct_answer}
          explanation={currentExercise.explanation}
          onContinue={handleContinue}
        />
      )}

      {/* ── Modals ── */}
      {isCompleteModalOpen && completionResult && (
        <LessonCompleteModal
          stats={completionResult}
          accuracy={correctCount / lessonData.exercises.length}
          timeSpentSeconds={Math.round((Date.now() - startTime) / 1000)}
          onFinish={() => router.push('/')}
        />
      )}

      {isOutOfHeartsOpen && (
        <OutOfHeartsModal
          onRefill={handleRefillInLesson}
          onQuit={() => router.push('/')}
          gems={user?.gems ?? 0}
        />
      )}

      {isQuitModalOpen && (
        <QuitLessonModal
          onKeepPracticing={() => setIsQuitModalOpen(false)}
          onQuit={() => router.push('/')}
        />
      )}
    </div>
  );
}

export default function LearnPage() {
  return (
    <Suspense
      fallback={
        <div className="lesson-container" style={{ alignItems: 'center', justifyContent: 'center' }}>
          <div className="loading-spinner" />
        </div>
      }
    >
      <LessonContent />
    </Suspense>
  );
}
