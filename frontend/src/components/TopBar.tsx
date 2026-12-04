'use client';

import React from 'react';
import { useUser } from '@/context/UserContext';
import { sounds } from '@/lib/sound';

export function TopBar() {
  const { user, openRefillModal } = useUser();

  if (!user) return null;

  return (
    <header className="topbar">
      {/* Course Flag badge */}
      <div
        className="topbar-stat"
        title="Learning Spanish"
        style={{ marginRight: 'auto' }}
        onClick={() => sounds.playClick()}
      >
        <span className="topbar-stat-icon" style={{ fontSize: '24px' }}>🇪🇸</span>
        <span className="topbar-stat-value" style={{ color: 'var(--eel)' }}>Spanish</span>
      </div>

      {/* Streak */}
      <div
        className="topbar-stat stat-streak"
        title={`${user.current_streak} Day Streak`}
        onClick={() => sounds.playClick()}
      >
        <span className="topbar-stat-icon">🔥</span>
        <span className="topbar-stat-value">{user.current_streak}</span>
      </div>

      <div>
        <h4>50</h4>
      </div>
      {/* XP */}
      <div
        className="topbar-stat stat-xp"
        title={`${user.total_xp} Total XP`}
        onClick={() => sounds.playClick()}
      >
        <span className="topbar-stat-icon">⚡</span>
        <span className="topbar-stat-value">{user.total_xp}</span>
      </div>

      {/* Gems */}
      <div
        className="topbar-stat stat-gems"
        title={`${user.gems} Gems`}
        onClick={() => sounds.playClick()}
      >
        <span className="topbar-stat-icon">💎</span>
        <span className="topbar-stat-value">{user.gems}</span>
      </div>

      {/* Hearts */}
      <div
        className="topbar-stat stat-hearts"
        title={`${user.hearts} Hearts (Click to refill)`}
        onClick={() => {
          sounds.playClick();
          openRefillModal();
        }}
        style={{
          border: '2px solid var(--border)',
          borderRadius: '12px',
          background: user.hearts <= 1 ? 'var(--red-light)' : 'transparent',
        }}
      >
        <span className="topbar-stat-icon">❤️</span>
        <span className="topbar-stat-value">{user.hearts}</span>
        {user.hearts < 5 && (
          <span style={{ fontSize: '10px', background: 'var(--red)', color: 'white', padding: '1px 5px', borderRadius: '8px', fontWeight: 800 }}>
            +
          </span>
        )}
      </div>
    </header>
  );
}
