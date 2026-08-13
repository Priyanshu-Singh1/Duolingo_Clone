'use client';

import React, { useState } from 'react';
import { useUser } from '@/context/UserContext';
import { sounds } from '@/lib/sound';
import { MascotDuo } from './MascotDuo';

export function HeartRefillModal() {
  const { user, isRefillModalOpen, closeRefillModal, refillUserHearts } = useUser();
  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  if (!isRefillModalOpen || !user) return null;

  const handleRefill = async () => {
    setLoading(true);
    setErrorMsg(null);
    try {
      const res = await refillUserHearts();
      if (res.success) {
        sounds.playCorrect();
        closeRefillModal();
      } else {
        sounds.playIncorrect();
        setErrorMsg(res.message);
      }
    } catch {
      setErrorMsg('Something went wrong. Try again.');
    } finally {
      setLoading(false);
    }
  };

  const REFILL_COST = 350;
  const canAfford = user.gems >= REFILL_COST;

  return (
    <div className="modal-overlay" onClick={closeRefillModal}>
      <div className="modal-card" onClick={(e) => e.stopPropagation()}>
        <button
          onClick={() => {
            sounds.playClick();
            closeRefillModal();
          }}
          style={{
            position: 'absolute',
            top: '16px',
            right: '16px',
            background: 'var(--polar)',
            border: 'none',
            borderRadius: '50%',
            width: '32px',
            height: '32px',
            fontWeight: 800,
            cursor: 'pointer',
            color: 'var(--wolf)',
          }}
        >
          ✕
        </button>

        <MascotDuo mood={user.hearts <= 1 ? 'sad' : 'thinking'} size={100} />

        <h2 className="modal-title" style={{ marginTop: '12px' }}>
          Refill Hearts
        </h2>
        <p className="modal-subtitle">
          You currently have <strong>{user.hearts} / 5</strong> hearts. Hearts allow you to make mistakes during lessons.
        </p>

        {errorMsg && (
          <div style={{ color: 'var(--red)', fontWeight: 700, fontSize: '14px', marginBottom: '16px' }}>
            {errorMsg}
          </div>
        )}

        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          <button
            className={`btn ${canAfford ? 'btn-red' : 'btn-disabled'} btn-full`}
            onClick={handleRefill}
            disabled={!canAfford || loading || user.hearts >= 5}
          >
            {loading ? 'Refilling...' : user.hearts >= 5 ? 'Hearts Already Full' : `Refill Full Hearts (${REFILL_COST} 💎)`}
          </button>

          <div style={{ fontSize: '13px', color: 'var(--wolf)', fontWeight: 600 }}>
            Your balance: <strong>{user.gems} 💎 Gems</strong>
          </div>

          <button
            className="btn btn-ghost btn-full"
            onClick={() => {
              sounds.playClick();
              closeRefillModal();
            }}
          >
            Keep Practicing
          </button>
        </div>
      </div>
    </div>
  );
}
