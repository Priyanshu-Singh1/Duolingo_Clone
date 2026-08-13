'use client';

import React, { useState } from 'react';
import { useUser } from '@/context/UserContext';
import { sounds } from '@/lib/sound';
import confetti from 'canvas-confetti';
import { MascotDuo } from '@/components/MascotDuo';

interface ShopItem {
  id: string;
  title: string;
  description: string;
  icon: string;
  cost: number;
  type: 'hearts' | 'streak_freeze' | 'double_or_nothing' | 'super';
}

export default function ShopPage() {
  const { user, refillUserHearts } = useUser();
  const [purchased, setPurchased] = useState<Record<string, boolean>>({});
  const [message, setMessage] = useState<string | null>(null);

  const items: ShopItem[] = [
    {
      id: 'hearts_refill',
      title: 'Full Hearts Refill',
      description: 'Get back to 5 full hearts immediately so you can keep practicing without worry.',
      icon: '❤️',
      cost: 350,
      type: 'hearts',
    },
    {
      id: 'streak_freeze',
      title: 'Streak Freeze',
      description: 'Streak Freeze allows your streak to remain in place for one full day of inactivity.',
      icon: '🧊',
      cost: 200,
      type: 'streak_freeze',
    },
    {
      id: 'double_or_nothing',
      title: 'Double or Nothing',
      description: 'Attempt to maintain a 7-day streak to double your 50 gem wager.',
      icon: '💎',
      cost: 50,
      type: 'double_or_nothing',
    },
    {
      id: 'super_duo',
      title: 'Super Duolingo (Mocked)',
      description: 'Unlock unlimited hearts, personalized practice, and zero interruptions.',
      icon: '👑',
      cost: 1000,
      type: 'super',
    },
  ];

  const handleBuy = async (item: ShopItem) => {
    if (!user) return;

    if (item.type === 'hearts') {
      const res = await refillUserHearts();
      if (res.success) {
        sounds.playCorrect();
        confetti({ particleCount: 40, spread: 60 });
        setMessage('Hearts fully refilled!');
        setTimeout(() => setMessage(null), 3000);
      } else {
        sounds.playIncorrect();
        setMessage(res.message);
        setTimeout(() => setMessage(null), 3000);
      }
      return;
    }

    if (user.gems < item.cost) {
      sounds.playIncorrect();
      setMessage('Not enough gems!');
      setTimeout(() => setMessage(null), 3000);
      return;
    }

    sounds.playCorrect();
    confetti({ particleCount: 40, spread: 60 });
    user.gems -= item.cost;
    setPurchased((prev) => ({ ...prev, [item.id]: true }));
    setMessage(`Successfully acquired ${item.title}!`);
    setTimeout(() => setMessage(null), 3000);
  };

  return (
    <div>
      {/* Shop Header */}
      <div
        style={{
          background: 'linear-gradient(135deg, #CE82FF 0%, #9B59F5 100%)',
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
            Item Store
          </div>
          <h1 style={{ fontSize: '28px', fontWeight: 900, margin: '4px 0 8px' }}>
            🛍️ Gem Shop
          </h1>
          <p style={{ fontSize: '14px', fontWeight: 600, opacity: 0.9 }}>
            Use your earned gems to buy power-ups and protect your streak!
          </p>
        </div>
        <MascotDuo mood="happy" size={80} />
      </div>

      {message && (
        <div
          style={{
            background: 'var(--green-light)',
            border: '2px solid var(--green)',
            borderRadius: '12px',
            padding: '12px 16px',
            fontWeight: 800,
            color: 'var(--green-dark)',
            marginBottom: '20px',
            textAlign: 'center',
          }}
        >
          {message}
        </div>
      )}

      {/* Gem Balance Banner */}
      <div
        style={{
          background: 'var(--polar)',
          border: '2px solid var(--border)',
          borderRadius: '12px',
          padding: '12px 16px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          marginBottom: '24px',
        }}
      >
        <div style={{ fontWeight: 800, fontSize: '15px' }}>Your Balance</div>
        <div style={{ fontWeight: 900, fontSize: '18px', color: 'var(--blue-dark)', display: 'flex', alignItems: 'center', gap: '6px' }}>
          <span>💎</span> {user?.gems ?? 0} Gems
        </div>
      </div>

      {/* Shop Items List */}
      <div style={{ display: 'flex', flexDirection: 'column', gap: '16px' }}>
        {items.map((item) => {
          const isBought = purchased[item.id];
          const canAfford = (user?.gems ?? 0) >= item.cost;

          return (
            <div
              key={item.id}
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
                  background: 'var(--polar)',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontSize: '32px',
                  flexShrink: 0,
                }}
              >
                {item.icon}
              </div>

              <div style={{ flex: 1 }}>
                <div style={{ fontWeight: 800, fontSize: '16px', color: 'var(--eel)', marginBottom: '4px' }}>
                  {item.title}
                </div>
                <div style={{ fontSize: '14px', color: 'var(--wolf)', fontWeight: 600 }}>
                  {item.description}
                </div>
              </div>

              <div style={{ flexShrink: 0 }}>
                {isBought ? (
                  <span style={{ fontWeight: 800, color: 'var(--green-dark)', fontSize: '14px' }}>
                    ✓ Equipped
                  </span>
                ) : (
                  <button
                    className={`btn ${canAfford ? 'btn-blue' : 'btn-disabled'} btn-sm`}
                    onClick={() => handleBuy(item)}
                    disabled={!canAfford}
                  >
                    {item.cost} 💎
                  </button>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
