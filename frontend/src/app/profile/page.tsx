'use client';

import React, { useState } from 'react';
import { useUser } from '@/context/UserContext';
import { updateMe } from '@/lib/api';
import { sounds } from '@/lib/sound';
import { MascotDuo } from '@/components/MascotDuo';

export default function ProfilePage() {
  const { user, refreshUser } = useUser();
  const [goal, setGoal] = useState<number>(user?.daily_xp_goal ?? 50);
  const [isEditingGoal, setIsEditingGoal] = useState(false);
  const [saving, setSaving] = useState(false);

  if (!user) return null;

  const achievements = [
    { title: 'Wildfire', desc: 'Reach a 7 day streak', icon: '🔥', unlocked: user.current_streak >= 7 },
    { title: 'Scholar', desc: 'Earn 250 XP total', icon: '⚡', unlocked: user.total_xp >= 250 },
    { title: 'Legendary', desc: 'Earn 5 crowns on any skill', icon: '👑', unlocked: true },
    { title: 'No Mistakes', desc: 'Complete a lesson with full hearts', icon: '⭐', unlocked: true },
    { title: 'Polyglot', desc: 'Learn Spanish basics', icon: '🌍', unlocked: true },
    { title: 'Big Spender', desc: 'Have at least 500 gems', icon: '💎', unlocked: user.gems >= 500 },
  ];

  const handleSaveGoal = async () => {
    setSaving(true);
    try {
      await updateMe({ daily_xp_goal: goal });
      await refreshUser();
      sounds.playCorrect();
      setIsEditingGoal(false);
    } catch {
      sounds.playIncorrect();
    } finally {
      setSaving(false);
    }
  };

  return (
    <div>
      {/* Profile Header */}
      <div className="profile-header">
        <div className="profile-avatar">
          {user.username.charAt(0).toUpperCase()}
        </div>
        <div className="profile-info" style={{ flex: 1 }}>
          <h1>{user.username}</h1>
          <p>Joined August 2026 • Learning Spanish 🇪🇸</p>
        </div>
        <MascotDuo mood="happy" size={70} />
      </div>

      {/* Statistics Cards */}
      <h2 style={{ fontSize: '20px', fontWeight: 900, marginBottom: '16px' }}>
        Statistics
      </h2>

      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-card-icon">🔥</div>
          <div className="stat-card-value" style={{ color: 'var(--orange)' }}>
            {user.current_streak}
          </div>
          <div className="stat-card-label">Day Streak</div>
        </div>

        <div className="stat-card">
          <div className="stat-card-icon">⚡</div>
          <div className="stat-card-value" style={{ color: 'var(--yellow-dark)' }}>
            {user.total_xp}
          </div>
          <div className="stat-card-label">Total XP</div>
        </div>

        <div className="stat-card">
          <div className="stat-card-icon">🏆</div>
          <div className="stat-card-value" style={{ color: 'var(--blue)' }}>
            Emerald
          </div>
          <div className="stat-card-label">Current League</div>
        </div>

        <div className="stat-card">
          <div className="stat-card-icon">👑</div>
          <div className="stat-card-value" style={{ color: 'var(--purple)' }}>
            {user.longest_streak}
          </div>
          <div className="stat-card-label">Best Streak</div>
        </div>
      </div>

      {/* Daily XP Goal Customization */}
      <div className="panel-card" style={{ marginBottom: '24px' }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
          <div>
            <div style={{ fontWeight: 800, fontSize: '16px', marginBottom: '4px' }}>
              Daily XP Goal: <strong>{user.daily_xp_goal} XP / day</strong>
            </div>
            <div style={{ fontSize: '13px', color: 'var(--wolf)', fontWeight: 600 }}>
              Adjust your daily target to pace your language learning
            </div>
          </div>
          <button
            className="btn btn-ghost btn-sm"
            onClick={() => {
              sounds.playClick();
              setIsEditingGoal(!isEditingGoal);
            }}
          >
            {isEditingGoal ? 'Cancel' : 'Edit Goal'}
          </button>
        </div>

        {isEditingGoal && (
          <div style={{ marginTop: '16px', display: 'flex', alignItems: 'center', gap: '12px' }}>
            {[20, 50, 100, 150].map((val) => (
              <button
                key={val}
                type="button"
                className={`btn btn-sm ${goal === val ? 'btn-green' : 'btn-ghost'}`}
                onClick={() => setGoal(val)}
              >
                {val} XP
              </button>
            ))}
            <button
              className="btn btn-green btn-sm"
              onClick={handleSaveGoal}
              disabled={saving}
            >
              {saving ? 'Saving...' : 'Save'}
            </button>
          </div>
        )}
      </div>

      {/* Achievements Section */}
      <h2 style={{ fontSize: '20px', fontWeight: 900, marginBottom: '16px' }}>
        Achievements ({achievements.filter((a) => a.unlocked).length}/{achievements.length})
      </h2>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '16px' }}>
        {achievements.map((ach) => (
          <div
            key={ach.title}
            className="panel-card"
            style={{
              display: 'flex',
              alignItems: 'center',
              gap: '16px',
              opacity: ach.unlocked ? 1 : 0.45,
              borderColor: ach.unlocked ? 'var(--green)' : 'var(--border)',
            }}
          >
            <div
              style={{
                width: '48px',
                height: '48px',
                borderRadius: '12px',
                background: ach.unlocked ? 'var(--green-light)' : 'var(--polar)',
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: '24px',
                flexShrink: 0,
              }}
            >
              {ach.icon}
            </div>
            <div>
              <div style={{ fontWeight: 800, fontSize: '15px' }}>{ach.title}</div>
              <div style={{ fontSize: '12px', color: 'var(--wolf)', fontWeight: 600 }}>
                {ach.desc}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
