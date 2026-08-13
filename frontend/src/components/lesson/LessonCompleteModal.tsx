'use client';

import React, { useEffect } from 'react';
import confetti from 'canvas-confetti';
import { CompleteLessonResponse } from '@/lib/api';
import { sounds } from '@/lib/sound';
import { MascotDuo } from '../MascotDuo';

interface LessonCompleteModalProps {
  stats: CompleteLessonResponse;
  accuracy: number;
  timeSpentSeconds: number;
  onFinish: () => void;
}

export function LessonCompleteModal({
  stats,
  accuracy,
  timeSpentSeconds,
  onFinish,
}: LessonCompleteModalProps) {
  useEffect(() => {
    sounds.playComplete();

    // Fire celebratory confetti bursts
    const end = Date.now() + 1500;
    const colors = ['#58CC02', '#FFC800', '#1CB0F6', '#FF4B4B', '#CE82FF'];

    (function frame() {
      confetti({
        particleCount: 4,
        angle: 60,
        spread: 55,
        origin: { x: 0 },
        colors,
      });
      confetti({
        particleCount: 4,
        angle: 120,
        spread: 55,
        origin: { x: 1 },
        colors,
      });

      if (Date.now() < end) {
        requestAnimationFrame(frame);
      }
    })();
  }, []);

  const minutes = Math.floor(timeSpentSeconds / 60);
  const seconds = timeSpentSeconds % 60;
  const timeFormatted = `${minutes}:${seconds < 10 ? '0' : ''}${seconds}`;

  return (
    <div className="modal-overlay">
      <div className="modal-card">
        <MascotDuo mood="excited" size={130} />

        <h1 className="modal-title" style={{ marginTop: '16px' }}>
          Lesson Complete!
        </h1>
        <p className="modal-subtitle">
          {stats.is_perfect
            ? '⭐ Perfect Lesson! Zero mistakes!'
            : 'Great job completing another lesson!'}
        </p>

        {/* XP Award Badge */}
        <div className="modal-xp-badge">
          <span style={{ fontSize: '24px' }}>⚡</span>
          <span className="modal-xp-badge-value">+{stats.xp_earned}</span>
          <span className="modal-xp-badge-label">XP EARNED</span>
        </div>

        {/* Stats Grid */}
        <div className="modal-stats">
          <div className="modal-stat">
            <span className="modal-stat-icon">🎯</span>
            <span className="modal-stat-value">{Math.round(accuracy * 100)}%</span>
            <span className="modal-stat-label">Accuracy</span>
          </div>

          <div className="modal-stat">
            <span className="modal-stat-icon">⏱️</span>
            <span className="modal-stat-value">{timeFormatted}</span>
            <span className="modal-stat-label">Speed</span>
          </div>

          <div className="modal-stat">
            <span className="modal-stat-icon">🔥</span>
            <span className="modal-stat-value" style={{ color: 'var(--orange)' }}>
              {stats.current_streak}
            </span>
            <span className="modal-stat-label">Streak</span>
          </div>
        </div>

        {/* Adaptive Difficulty Banner */}
        {stats.adaptive_message && (
          <div
            style={{
              background: stats.difficulty_changed === 'increased' ? 'var(--green-pale)' : stats.difficulty_changed === 'decreased' ? 'var(--orange-light, #FFF2DD)' : 'var(--blue-light)',
              border: `2px solid ${stats.difficulty_changed === 'increased' ? 'var(--green)' : stats.difficulty_changed === 'decreased' ? 'var(--orange)' : 'var(--blue)'}`,
              borderRadius: '12px',
              padding: '10px 14px',
              fontWeight: 800,
              color: stats.difficulty_changed === 'increased' ? 'var(--green-dark)' : stats.difficulty_changed === 'decreased' ? 'var(--orange-dark, #C27000)' : 'var(--blue-dark)',
              marginBottom: '16px',
              fontSize: '13px',
              textAlign: 'left',
              lineHeight: 1.4,
            }}
          >
            <div style={{ display: 'flex', alignItems: 'center', gap: '6px', marginBottom: '2px', fontWeight: 900 }}>
              <span>{stats.difficulty_changed === 'increased' ? '📈 Difficulty Increased!' : stats.difficulty_changed === 'decreased' ? '💡 Smart Adaptation' : '🎯 Level Maintained'}</span>
              <span style={{ fontSize: '11px', opacity: 0.85 }}>({stats.adaptive_level_name ?? `Level ${stats.adaptive_level}`})</span>
            </div>
            <div style={{ fontSize: '12px', fontWeight: 600 }}>{stats.adaptive_message}</div>
          </div>
        )}

        {stats.level_up && (
          <div
            style={{
              background: 'var(--yellow-light, #FFF4CC)',
              border: '2px solid var(--yellow)',
              borderRadius: '12px',
              padding: '8px 16px',
              fontWeight: 800,
              color: 'var(--yellow-dark)',
              marginBottom: '16px',
              fontSize: '14px',
            }}
          >
            👑 Crown Level Up: Level {stats.skill_progress.crown_level}!
          </div>
        )}

        <button
          className="btn btn-green btn-full btn-lg"
          onClick={() => {
            sounds.playClick();
            onFinish();
          }}
        >
          Continue
        </button>
      </div>
    </div>
  );
}
