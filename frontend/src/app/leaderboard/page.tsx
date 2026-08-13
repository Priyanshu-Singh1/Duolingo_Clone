'use client';

import React, { useEffect, useState } from 'react';
import { getLeaderboard, LeaderboardEntry } from '@/lib/api';
import { useUser } from '@/context/UserContext';
import { MascotDuo } from '@/components/MascotDuo';

export default function LeaderboardPage() {
  const { user } = useUser();
  const [entries, setEntries] = useState<LeaderboardEntry[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getLeaderboard()
      .then((data) => setEntries(data))
      .catch((err) => console.error('Failed to load leaderboard:', err))
      .finally(() => setLoading(false));
  }, []);

  return (
    <div className="leaderboard-page">
      {/* League Header */}
      <div
        style={{
          background: 'linear-gradient(135deg, #FFC800 0%, #FF9600 100%)',
          borderRadius: '16px',
          padding: '24px',
          color: 'white',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          marginBottom: '24px',
        }}
      >
        <div>
          <div style={{ fontSize: '13px', fontWeight: 800, textTransform: 'uppercase', letterSpacing: '1px', opacity: 0.9 }}>
            Weekly League
          </div>
          <h1 style={{ fontSize: '28px', fontWeight: 900, margin: '4px 0 8px' }}>
            🏆 Emerald League
          </h1>
          <p style={{ fontSize: '14px', fontWeight: 600, opacity: 0.9 }}>
            Top 3 advance to the Diamond League! Ends in 3 days.
          </p>
        </div>
        <MascotDuo mood="streak" size={90} />
      </div>

      {loading ? (
        <div className="loading-spinner" />
      ) : (
        <div className="leaderboard-list">
          {entries.map((entry) => {
            const isMe = entry.is_me || (user && entry.username === user.username);
            let rankBadge = '';
            if (entry.rank === 1) rankBadge = '🥇';
            else if (entry.rank === 2) rankBadge = '🥈';
            else if (entry.rank === 3) rankBadge = '🥉';

            return (
              <div
                key={entry.username}
                className={`leaderboard-entry ${isMe ? 'is-me' : ''}`}
              >
                <div className="rank">
                  {rankBadge || entry.rank}
                </div>

                <div className="avatar">
                  {entry.country_flag || '🌍'}
                </div>

                <div className="user-info">
                  <div className="username">
                    {entry.username} {isMe && <span style={{ color: 'var(--green-dark)' }}>(You)</span>}
                  </div>
                  <div className="streak-info">
                    🔥 {entry.current_streak} day streak
                  </div>
                </div>

                <div className="xp-badge">
                  ⚡ {entry.total_xp} XP
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
