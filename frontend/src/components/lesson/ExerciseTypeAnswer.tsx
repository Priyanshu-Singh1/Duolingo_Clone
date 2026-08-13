'use client';

import React from 'react';
import { Exercise } from '@/lib/api';
import { sounds } from '@/lib/sound';

interface ExerciseTypeAnswerProps {
  exercise: Exercise;
  typedAnswer: string;
  onTypedChange: (val: string) => void;
  isChecked: boolean;
  isCorrect: boolean | null;
}

export function ExerciseTypeAnswer({
  exercise,
  typedAnswer,
  onTypedChange,
  isChecked,
  isCorrect,
}: ExerciseTypeAnswerProps) {
  let inputStatus = '';
  if (isChecked) {
    inputStatus = isCorrect ? 'correct' : 'incorrect';
  }

  const handleSpecialChar = (char: string) => {
    sounds.playClick();
    onTypedChange(typedAnswer + char);
  };

  const specialChars = ['á', 'é', 'í', 'ó', 'ú', 'ñ', '¿', '¡'];

  return (
    <div style={{ width: '100%' }}>
      <div className="exercise-direction">Write this in Spanish</div>

      <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '24px' }}>
        <button
          onClick={() => sounds.speakSpanish(exercise.correct_answer)}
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

      <div className="type-answer-wrapper">
        <textarea
          className={`type-answer-input ${inputStatus}`}
          rows={3}
          value={typedAnswer}
          onChange={(e) => onTypedChange(e.target.value)}
          placeholder="Type in Spanish..."
          disabled={isChecked}
          autoFocus
        />
      </div>

      {/* Special character buttons */}
      {!isChecked && (
        <div style={{ display: 'flex', gap: '8px', justifyContent: 'center', marginTop: '12px', flexWrap: 'wrap' }}>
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
