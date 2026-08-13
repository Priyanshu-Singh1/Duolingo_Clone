'use client';

import React, { useState } from 'react';
import { useUser } from '@/context/UserContext';
import { sounds } from '@/lib/sound';
import confetti from 'canvas-confetti';
import { MascotDuo } from '@/components/MascotDuo';

interface Quest {
  id: number;
  title: string;
  description: string;
  icon: string;
  target: number;
  current: number;
  rewardGems: number;
  claimed: boolean;
}

export function QuestsPage() {
  const { user, refreshUser } = useUser();

  const [quests, setQuests] = useState<Quest[]>([
    {
      id: 1,
      title: 'Earn XP Today',
      description: `Earn ${user?.daily_xp_goal ?? 50} XP to complete your daily goal`,
      icon: '⚡',
      target: user?.daily_xp_goal ?? 50,
      current: user?.today_xp ?? 20,
      rewardGems: 20,
      claimed: false,
    },
    {
      id: 2,
      title: 'Keep the Flame Alive',
      description: 'Complete at least 1 lesson to maintain your streak',
      icon: '🔥',
      target: 1,
      current: 1,
      rewardGems: 15,
      claimed: false,
    },
    {
      id: 3,
      title: 'Perfect Score',
      description: 'Score 100% in any lesson without losing hearts',
      icon: '⭐',
      target: 1,
      current: 1,
      rewardGems: 25,
      claimed: false,
    },
    {
      id: 4,
      title: 'Vocabulary Master',
      description: 'Match 15 word pairs in matching exercises',
      icon: '📚',
      target: 15,
      current: 12,
      rewardGems: 30,
      claimed: false,
    },
  ]);

  const handleClaim = (questId: number, reward: number) => {
    sounds.playCorrect();
    confetti({ particleCount: 30, spread: 60, origin: { y: 0.7 } });

    setQuests((prev) =>
      prev.map((q) => (q.id === questId ? { ...q, claimed: true } : q))
    );

    if (user) {
      user.gems += reward;
    }
  };

  return (
    <div>
      <div
        style={{
          background: 'linear-gradient(135deg, #1CB0F6 0%, #2B70C9 100%)',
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
            Daily Challenges
          </div>
          <h1 style={{ fontSize: '28px', fontWeight: 900, margin: '4px 0 8px' }}>
            🎯 Daily Quests
          </h1>
          <p style={{ fontSize: '14px', fontWeight: 600, opacity: 0.9 }}>
            Complete quests daily to earn bonus gems and badges!
          </p>
        </div>
        <MascotDuo mood="happy" size={80} />
      </div>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
        {quests.map((quest) => {
          const isComplete = quest.current >= quest.target;
          const pct = Math.min(100, Math.round((quest.current / quest.target) * 100));

          return (
            <div
              key={quest.id}
              className="panel-card"
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: '20px',
                padding: '20px',
              }}
            >
              <div
                style={{
                  width: '56px',
                  height: '56px',
                  borderRadius: '16px',
                  background: isComplete ? 'var(--green-light)' : 'var(--polar)',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontSize: '28px',
                  flexShrink: 0,
                }}
              >
                {quest.icon}
              </div>

              <div style={{ flex: 1 }}>
                <div style={{ fontWeight: 800, fontSize: '16px', color: 'var(--eel)', marginBottom: '4px' }}>
                  {quest.title}
                </div>
                <div style={{ fontSize: '14px', color: 'var(--wolf)', fontWeight: 600, marginBottom: '10px' }}>
                  {quest.description}
                </div>

                <div className="progress-bar-track" style={{ height: '12px' }}>
                  <div
                    className="progress-bar-fill"
                    style={{
                      width: `${pct}%`,
                      background: isComplete ? 'var(--green)' : undefined,
                    }}
                  />
                </div>
                <div style={{ fontSize: '12px', fontWeight: 700, color: 'var(--wolf)', marginTop: '4px', textAlign: 'right' }}>
                  {quest.current} / {quest.target}
                </div>
              </div>

              <div style={{ flexShrink: 0 }}>
                {quest.claimed ? (
                  <span style={{ fontWeight: 800, color: 'var(--green-dark)', fontSize: '14px' }}>
                    ✓ Claimed
                  </span>
                ) : isComplete ? (
                  <button
                    className="btn btn-green btn-sm"
                    onClick={() => handleClaim(quest.id, quest.rewardGems)}
                  >
                    Claim +{quest.rewardGems} 💎
                  </button>
                ) : (
                  <div style={{ fontSize: '13px', fontWeight: 700, color: 'var(--wolf)', textAlign: 'center' }}>
                    +{quest.rewardGems} 💎
                  </div>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}

export default QuestsPage;
