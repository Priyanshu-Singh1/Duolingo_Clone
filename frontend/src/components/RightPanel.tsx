'use client';

import React, { useState, useEffect } from 'react';
import Link from 'next/link';
import { useUser } from '@/context/UserContext';
import { getLeaderboard, LeaderboardEntry } from '@/lib/api';
import { sounds } from '@/lib/sound';

export function RightPanel() {
  const { user, openRefillModal } = useUser();
  const [topUsers, setTopUsers] = useState<LeaderboardEntry[]>([]);

  useEffect(() => {
    getLeaderboard()
      .then((data) => setTopUsers(data.slice(0, 5)))
      .catch(() => {});
  }, []);

  if (!user) return null;

  const goalPercent = Math.min(100, Math.round((user.today_xp / user.daily_xp_goal) * 100));

  return (
    <aside className="right-panel">
      {/* ─── Hearts & Super Banner ─── */}
      {user.hearts < 5 && (
        <div className="panel-card" style={{ borderColor: 'var(--red)', background: 'var(--red-light)' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '8px' }}>
            <span style={{ fontSize: '28px' }}>💔</span>
            <div>
              <div style={{ fontWeight: 900, color: 'var(--red-dark)', fontSize: '15px' }}>
                {user.hearts} / 5 Hearts Left
              </div>
              <div style={{ fontSize: '12px', color: 'var(--eel)', fontWeight: 600 }}>
                Refill with gems or practice
              </div>
            </div>
          </div>
          <button
            className="btn btn-red btn-sm btn-full"
            onClick={() => {
              sounds.playClick();
              openRefillModal();
            }}
          >
            Refill Hearts (350 💎)
          </button>
        </div>
      )}

      {/* ─── Daily Quest / XP Goal ─── */}
      <div className="panel-card xp-goal-card">
        <div className="panel-card-title">Daily XP Goal</div>
        <div className="xp-goal-progress">
          <div className="xp-goal-top">
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
              <span className="xp-goal-icon">🎯</span>
              <span style={{ fontWeight: 800, fontSize: '14px' }}>Earn {user.daily_xp_goal} XP today</span>
            </div>
            <div className="xp-goal-amounts">
              <strong>{user.today_xp}</strong> / {user.daily_xp_goal} XP
            </div>
          </div>
          <div className="progress-bar-track">
            <div className="progress-bar-fill" style={{ width: `${goalPercent}%` }} />
          </div>
          {goalPercent >= 100 ? (
            <div style={{ fontSize: '12px', fontWeight: 800, color: 'var(--green-dark)', textAlign: 'center', marginTop: '4px' }}>
              🎉 Daily goal completed!
            </div>
          ) : (
            <div style={{ fontSize: '12px', color: 'var(--wolf)', fontWeight: 600, textAlign: 'right' }}>
              {user.daily_xp_goal - user.today_xp} XP to go
            </div>
          )}
        </div>
      </div>

      {/* ─── Streak Card ─── */}
      <div className="panel-card streak-card">
        <div className="panel-card-title">Streak Counter</div>
        <div className="streak-flame">🔥</div>
        <div className="streak-count">{user.current_streak}</div>
        <div className="streak-label">Day Streak</div>
        <div style={{ fontSize: '12px', color: 'var(--wolf)', fontWeight: 600, marginTop: '8px' }}>
          Complete a lesson every day to build your streak!
        </div>
      </div>

      {/* ─── Leaderboard Preview ─── */}
      <div className="panel-card leaderboard-preview">
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '12px' }}>
          <div className="panel-card-title" style={{ margin: 0 }}>Leaderboard</div>
          <Link
            href="/leaderboard"
            style={{ fontSize: '12px', fontWeight: 800, color: 'var(--blue)', textDecoration: 'none' }}
            onClick={() => sounds.playClick()}
          >
            VIEW ALL →
          </Link>
        </div>

        <div>
          {topUsers.map((u) => {
            const isMe = u.is_me || u.username === user.username;
            return (
              <div key={u.username} className={`lb-entry ${isMe ? 'is-me' : ''}`}>
                <span className={`lb-rank ${u.rank === 1 ? 'gold' : u.rank === 2 ? 'silver' : u.rank === 3 ? 'bronze' : ''}`}>
                  {u.rank}
                </span>
                <div className="lb-avatar">
                  {u.country_flag || '🌍'}
                </div>
                <div className="lb-info">
                  <div className="lb-username">
                    {u.username} {isMe && ' (You)'}
                  </div>
                  <div className="lb-xp">{u.total_xp} XP</div>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* ─── Footer info ─── */}
      <div style={{ padding: '0 8px', fontSize: '11px', color: 'var(--wolf)', fontWeight: 600, textAlign: 'center', lineHeight: 1.6 }}>
        Duolingo Clone • Next.js + FastAPI + SQLite
      </div>
    </aside>
  );
}
