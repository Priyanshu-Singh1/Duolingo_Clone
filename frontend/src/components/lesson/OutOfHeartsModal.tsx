'use client';

import React from 'react';
import { sounds } from '@/lib/sound';
import { MascotDuo } from '../MascotDuo';

interface OutOfHeartsModalProps {
  onRefill: () => void;
  onQuit: () => void;
  gems: number;
}

export function OutOfHeartsModal({ onRefill, onQuit, gems }: OutOfHeartsModalProps) {
  const REFILL_COST = 350;
  const canAfford = gems >= REFILL_COST;

  return (
    <div className="modal-overlay">
      <div className="modal-card">
        <MascotDuo mood="sad" size={120} />

        <h1 className="modal-title" style={{ marginTop: '16px', color: 'var(--red)' }}>
          You ran out of hearts!
        </h1>
        <p className="modal-subtitle">
          Don&apos;t worry! You can refill hearts using your gems, or return to the home screen and practice.
        </p>

        <div style={{ display: 'flex', flexDirection: 'column', gap: '12px' }}>
          <button
            className={`btn ${canAfford ? 'btn-red' : 'btn-disabled'} btn-full btn-lg`}
            onClick={() => {
              sounds.playClick();
              onRefill();
            }}
            disabled={!canAfford}
          >
            Refill Full Hearts ({REFILL_COST} 💎)
          </button>

          <div style={{ fontSize: '13px', color: 'var(--wolf)', fontWeight: 600 }}>
            Your balance: <strong>{gems} 💎 Gems</strong>
          </div>

          <button
            className="btn btn-ghost btn-full"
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
