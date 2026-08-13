'use client';

import React, { useState, useEffect } from 'react';
import { Exercise } from '@/lib/api';
import { sounds } from '@/lib/sound';

interface ExerciseWordBankProps {
  exercise: Exercise;
  onUpdateAnswer: (answer: string) => void;
  isChecked: boolean;
  isCorrect: boolean | null;
}

export function ExerciseWordBank({
  exercise,
  onUpdateAnswer,
  isChecked,
  isCorrect,
}: ExerciseWordBankProps) {
  // Pool items with unique IDs so duplicates can be tracked
  const [bank, setBank] = useState<Array<{ id: number; word: string; used: boolean }>>([]);
  const [selectedWords, setSelectedWords] = useState<Array<{ id: number; word: string }>>([]);

  useEffect(() => {
    const initialBank = (exercise.word_bank || []).map((word, idx) => ({
      id: idx,
      word,
      used: false,
    }));
    setBank(initialBank);
    setSelectedWords([]);
    onUpdateAnswer('');
  }, [exercise, onUpdateAnswer]);

  const handleSelectWord = (item: { id: number; word: string }) => {
    if (isChecked) return;
    sounds.playClick();
    sounds.speakSpanish(item.word);

    const newSelected = [...selectedWords, item];
    setSelectedWords(newSelected);
    setBank((prev) =>
      prev.map((b) => (b.id === item.id ? { ...b, used: true } : b))
    );
    onUpdateAnswer(newSelected.map((s) => s.word).join(' '));
  };

  const handleDeselectWord = (item: { id: number; word: string }, index: number) => {
    if (isChecked) return;
    sounds.playClick();

    const newSelected = selectedWords.filter((_, i) => i !== index);
    setSelectedWords(newSelected);
    setBank((prev) =>
      prev.map((b) => (b.id === item.id ? { ...b, used: false } : b))
    );
    onUpdateAnswer(newSelected.map((s) => s.word).join(' '));
  };

  let answerBoxClass = '';
  if (isChecked) {
    answerBoxClass = isCorrect ? 'correct' : 'incorrect';
  } else if (selectedWords.length > 0) {
    answerBoxClass = 'has-words';
  }

  return (
    <div style={{ width: '100%' }}>
      <div className="exercise-direction">Arrange the words to translate</div>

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

      {/* Answer Slots Area */}
      <div className={`word-bank-answer ${answerBoxClass}`}>
        {selectedWords.length === 0 && (
          <span className="word-bank-answer-placeholder">Tap the words below to form your answer</span>
        )}
        {selectedWords.map((item, idx) => (
          <button
            key={`${item.id}-${idx}`}
            type="button"
            className="word-chip in-answer"
            onClick={() => handleDeselectWord(item, idx)}
            disabled={isChecked}
          >
            {item.word}
          </button>
        ))}
      </div>

      {/* Word Pool Area */}
      <div className="word-bank-pool">
        {bank.map((item) => (
          <button
            key={item.id}
            type="button"
            className={`word-chip ${item.used ? 'used' : ''}`}
            onClick={() => handleSelectWord(item)}
            disabled={item.used || isChecked}
          >
            {item.word}
          </button>
        ))}
      </div>
    </div>
  );
}
