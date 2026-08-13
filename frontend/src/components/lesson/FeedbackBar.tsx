'use client';

import React, { useEffect } from 'react';
import { sounds } from '@/lib/sound';

interface FeedbackBarProps {
  isCorrect: boolean;
  correctAnswer: string;
  explanation?: string;
  onContinue: () => void;
}

export function FeedbackBar({
  isCorrect,
  correctAnswer,
  explanation,
  onContinue,
}: FeedbackBarProps) {
  // Listen for Enter key to continue
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Enter') {
        e.preventDefault();
        onContinue();
      }
    };
    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [onContinue]);

  return (
    <div className={`feedback-bar ${isCorrect ? 'correct' : 'incorrect'}`}>
      <div className="feedback-icon">{isCorrect ? '✅' : '❌'}</div>

      <div className="feedback-content">
        <div className="feedback-title">{isCorrect ? 'Nicely done!' : 'Correct solution:'}</div>

        {!isCorrect && (
          <div className="feedback-answer" style={{ fontWeight: 800 }}>
            {correctAnswer}
          </div>
        )}

        {explanation && (
          <div className="feedback-explanation" style={{ marginTop: '4px' }}>
            💡 {explanation}
          </div>
        )}
      </div>

      <button
        className="feedback-continue-btn"
        onClick={() => {
          sounds.playClick();
          onContinue();
        }}
      >
        Continue (Enter ↵)
      </button>
    </div>
  );
}
