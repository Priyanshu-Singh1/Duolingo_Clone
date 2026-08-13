'use client';

import React, { useState } from 'react';
import { UnitData } from '@/lib/api';
import { SkillNode } from './SkillNode';
import { GuidebookModal } from './GuidebookModal';
import { sounds } from '@/lib/sound';

interface UnitSectionProps {
  unit: UnitData;
  activeSkillId: number | null;
}

export function UnitSection({ unit, activeSkillId }: UnitSectionProps) {
  const [guidebookOpen, setGuidebookOpen] = useState(false);

  // Determine zigzag offsets for nodes
  const offsets = ['', 'margin-left-80', '', 'margin-right-80'];

  return (
    <section className="path-section">
      {/* Unit Header Banner */}
      <div className="unit-banner" style={{ background: unit.color }}>
        <div className="unit-banner-left">
          <div className="unit-banner-label">Unit {unit.order_index}</div>
          <h2 className="unit-banner-title">{unit.title}</h2>
          <p className="unit-banner-desc">{unit.description}</p>
        </div>

        <button
          className="unit-banner-btn"
          onClick={() => {
            sounds.playClick();
            setGuidebookOpen(true);
          }}
        >
          📖 Guidebook
        </button>
      </div>

      {/* Path Nodes with winding connectors */}
      <div className="path-nodes">
        {unit.skills.map((skill, index) => {
          const isLast = index === unit.skills.length - 1;
          const isCurrent = skill.id === activeSkillId;
          const offsetStyle = index % 3 === 1 ? { transform: 'translateX(45px)' } : index % 3 === 2 ? { transform: 'translateX(-45px)' } : { transform: 'translateX(0)' };

          return (
            <React.Fragment key={skill.id}>
              <div className="path-node-row" style={offsetStyle}>
                <SkillNode skill={skill} isCurrentActive={isCurrent} />
              </div>

              {!isLast && (
                <div
                  className={`path-connector ${skill.progress.is_completed ? 'completed' : ''}`}
                />
              )}
            </React.Fragment>
          );
        })}
      </div>

      {/* Guidebook Modal */}
      <GuidebookModal
        isOpen={guidebookOpen}
        onClose={() => setGuidebookOpen(false)}
        unitTitle={unit.title}
        guidebookText={unit.guidebook_text}
        color={unit.color}
      />
    </section>
  );
}
