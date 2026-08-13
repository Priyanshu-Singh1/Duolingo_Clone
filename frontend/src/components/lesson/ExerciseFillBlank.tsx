'use client';

import React from 'react';
import { Exercise } from '@/lib/api';
import { sounds } from '@/lib/sound';

interface ExerciseFillBlankProps {
  exercise: Exercise;
  inputAnswer: string;
  onInputChange: (val: string) => void;
  isChecked: boolean;
  isCorrect: boolean | null;
}

export function ExerciseFillBlank({
  exercise,
  inputAnswer,
  onInputChange,
  isChecked,
  isCorrect,
}: ExerciseFillBlankProps) {
  // Check if prompt has '_____' or replace first occurrence
  const parts = exercise.prompt.split(/_{3,}/);

  let inputStatus = '';
  if (isChecked) {
    inputStatus = isCorrect ? 'correct' : 'incorrect';
  }

  const handleSpecialChar = (char: string) => {
    sounds.playClick();
    onInputChange(inputAnswer + char);
  };

  const specialChars = ['á', 'é', 'í', 'ó', 'ú', 'ñ', '¿', '¡'];

  return (
    <div style={{ width: '100%' }}>
      <div className="exercise-direction">Fill in the missing word</div>

      <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '24px' }}>
        <button
          onClick={() => sounds.speakSpanish(exercise.prompt.replace(/_{3,}/, exercise.correct_answer))}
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

        <div className="fill-blank-sentence" style={{ margin: 0 }}>
          {parts.length > 1 ? (
            <>
              {parts[0]}
              <input
                type="text"
                className={`fill-blank-input ${inputStatus}`}
                value={inputAnswer}
                onChange={(e) => onInputChange(e.target.value)}
                placeholder="type here..."
                disabled={isChecked}
                autoFocus
              />
              {parts[1]}
            </>
          ) : (
            <div>
              <div style={{ marginBottom: '16px' }}>{exercise.prompt}</div>
              <input
                type="text"
                className={`fill-blank-input ${inputStatus}`}
                value={inputAnswer}
                onChange={(e) => onInputChange(e.target.value)}
                placeholder="type missing word..."
                disabled={isChecked}
                autoFocus
              />
            </div>
          )}
        </div>
      </div>

      {/* Special character helpers */}
      {!isChecked && (
        <div style={{ display: 'flex', gap: '8px', justifyContent: 'center', marginTop: '16px', flexWrap: 'wrap' }}>
          {specialChars.map((char) => (
            <button
              key={char}
              type="button"
              className="word-chip"
              onClick={() => handleSpecialChar(char)}
              style={{ padding: '6px 12px', fontSize: '15px' }}
            >
              {char}
            </button>
          ))}
        </div>
      )}
    </div>
  );
}
