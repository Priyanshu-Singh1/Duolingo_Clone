'use client';

import React from 'react';
import { Exercise } from '@/lib/api';
import { sounds } from '@/lib/sound';

interface ExerciseMultipleChoiceProps {
  exercise: Exercise;
  selectedAnswer: string;
  onSelectAnswer: (answer: string) => void;
  isChecked: boolean;
  isCorrect: boolean | null;
}

export function ExerciseMultipleChoice({
  exercise,
  selectedAnswer,
  onSelectAnswer,
  isChecked,
  isCorrect,
}: ExerciseMultipleChoiceProps) {
  const letters = ['A', 'B', 'C', 'D'];

  return (
    <div style={{ width: '100%' }}>
      <div className="exercise-direction">Select the correct answer</div>

      <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '24px' }}>
        <button
          onClick={() => sounds.speakSpanish(exercise.prompt)}
          style={{
            background: 'var(--blue)',
            border: 'none',
            borderRadius: '50%',
            width: '44px',
            height: '44px',
            color: 'white',
            fontSize: '20px',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            cursor: 'pointer',
            flexShrink: 0,
            boxShadow: 'var(--shadow-blue)',
          }}
          title="Listen in Spanish"
        >
          🔊
        </button>
        <h1 className="exercise-prompt" style={{ margin: 0 }}>
          {exercise.prompt}
        </h1>
      </div>

      <div className="choice-grid">
        {exercise.options.map((option, idx) => {
          const isSelected = selectedAnswer === option;
          let statusClass = '';

          if (isChecked) {
            if (option === exercise.correct_answer) {
              statusClass = 'correct';
            } else if (isSelected && !isCorrect) {
              statusClass = 'incorrect';
            }
          } else if (isSelected) {
            statusClass = 'selected';
          }

          return (
            <button
              key={option}
              type="button"
              className={`choice-option ${statusClass}`}
              onClick={() => {
                if (!isChecked) {
                  sounds.playClick();
                  sounds.speakSpanish(option);
                  onSelectAnswer(option);
                }
              }}
              disabled={isChecked}
            >
              <span className="choice-letter">{letters[idx] || idx + 1}</span>
              <span style={{ flex: 1 }}>{option}</span>
            </button>
          );
        })}
      </div>
    </div>
  );
}
