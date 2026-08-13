'use client';

import React from 'react';
import { sounds } from '@/lib/sound';
import { MascotDuo } from '../MascotDuo';

interface QuitLessonModalProps {
  onKeepPracticing: () => void;
  onQuit: () => void;
}

export function QuitLessonModal({ onKeepPracticing, onQuit }: QuitLessonModalProps) {
  return (
    <div className="modal-overlay">
      <div className="modal-card">
        <MascotDuo mood="thinking" size={100} />

        <h2 className="modal-title" style={{ marginTop: '12px' }}>
          Wait, don&apos;t leave!
        </h2>
        <p className="modal-subtitle">
          If you quit now, you will lose your progress in this lesson.
        </p>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          <button
            className="btn btn-green btn-full"
            onClick={() => {
              sounds.playClick();
              onKeepPracticing();
            }}
          >
            Keep Practicing
          </button>

          <button
            className="btn btn-outline-red btn-full"
            onClick={() => {
              sounds.playClick();
              onQuit();
            }}
          >
            Quit Lesson
          </button>
        </div>
      </div>
    </div>
  );
}
