'use client';

import React from 'react';
import { sounds } from '@/lib/sound';

interface GuidebookModalProps {
  isOpen: boolean;
  onClose: () => void;
  unitTitle: string;
  guidebookText: string;
  color: string;
}

export function GuidebookModal({
  isOpen,
  onClose,
  unitTitle,
  guidebookText,
  color,
}: GuidebookModalProps) {
  if (!isOpen) return null;

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div
        className="modal-card guidebook-modal"
        onClick={(e) => e.stopPropagation()}
        style={{ borderTop: `8px solid ${color}` }}
      >
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginBottom: '16px' }}>
          <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <span style={{ fontSize: '24px' }}>📖</span>
            <h2 style={{ fontSize: '20px', fontWeight: 900, color: 'var(--eel)' }}>
              {unitTitle} Guidebook
            </h2>
          </div>
          <button
            onClick={() => {
              sounds.playClick();
              onClose();
            }}
            style={{
              background: 'var(--polar)',
              border: 'none',
              borderRadius: '50%',
              width: '32px',
              height: '32px',
              fontWeight: 800,
              fontSize: '16px',
              cursor: 'pointer',
              color: 'var(--wolf)',
            }}
          >
            ✕
          </button>
        </div>

        <div className="guidebook-body">
          {guidebookText.split('\n\n').map((block, i) => {
            if (block.startsWith('## ')) {
              return (
                <h3 key={i} style={{ fontSize: '18px', fontWeight: 800, color: 'var(--eel)', margin: '16px 0 8px' }}>
                  {block.replace('## ', '')}
                </h3>
              );
            }
            if (block.startsWith('- ')) {
              const lines = block.split('\n');
              return (
                <ul key={i}>
                  {lines.map((line, liIdx) => (
                    <li key={liIdx}>{line.replace(/^- /, '')}</li>
                  ))}
                </ul>
              );
            }
            return (
              <p key={i} style={{ marginBottom: '12px' }}>
                {block}
              </p>
            );
          })}
        </div>

        <button
          className="btn btn-green btn-full"
          style={{ marginTop: '20px' }}
          onClick={() => {
            sounds.playClick();
            onClose();
          }}
        >
          Got It!
        </button>
      </div>
    </div>
  );
}
