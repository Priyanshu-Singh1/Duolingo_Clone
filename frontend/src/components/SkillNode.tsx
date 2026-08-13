'use client';

import React from 'react';
import { useRouter } from 'next/navigation';
import { SkillData } from '@/lib/api';
import { sounds } from '@/lib/sound';

interface SkillNodeProps {
  skill: SkillData;
  isCurrentActive: boolean;
  offsetClass?: string;
}

export function SkillNode({ skill, isCurrentActive, offsetClass = '' }: SkillNodeProps) {
  const router = useRouter();
  const isLocked = skill.is_locked;
  const isCompleted = skill.progress.is_completed || skill.progress.crown_level === 5;
  const inProgress = !isLocked && !isCompleted && skill.progress.lessons_completed > 0;

  const handleClick = () => {
    if (isLocked) {
      sounds.playIncorrect();
      return;
    }
    sounds.playClick();
    router.push(`/learn?skill=${skill.id}`);
  };

  // Determine node visual state
  let stateClass = 'state-locked';
  if (!isLocked) {
    if (isCompleted) {
      stateClass = skill.progress.crown_level === 5 ? 'state-legendary' : 'state-completed';
    } else if (isCurrentActive) {
      stateClass = 'state-available';
    } else if (inProgress) {
      stateClass = 'state-in-progress';
    } else {
      stateClass = 'state-available';
    }
  }

  if (skill.is_checkpoint) {
    stateClass += ' state-checkpoint';
  }

  return (
    <div className={`skill-node-wrapper ${isLocked ? 'locked' : ''} ${offsetClass}`} onClick={handleClick}>
      {/* Node button */}
      <div className={`skill-node ${stateClass}`}>
        {isLocked ? (
          <span className="skill-node-lock">🔒</span>
        ) : isCompleted ? (
          <span className="skill-node-icon">✓</span>
        ) : (
          <span className="skill-node-icon">{skill.icon_emoji}</span>
        )}
      </div>

      {/* START / CONTINUE floating badge on current active node */}
      {isCurrentActive && !isLocked && !isCompleted && (
        <button
          className="node-start-btn"
          onClick={(e) => {
            e.stopPropagation();
            handleClick();
          }}
        >
          {skill.progress.lessons_completed > 0 ? 'CONTINUE' : 'START'}
        </button>
      )}

      {/* Crowns / Stars display */}
      {!isLocked && (
        <div className="skill-crowns">
          {[1, 2, 3, 4, 5].map((star) => (
            <span
              key={star}
              className={`crown-star ${star <= skill.progress.crown_level ? '' : 'empty'}`}
            >
              ★
            </span>
          ))}
        </div>
      )}

      {/* Skill Title */}
      <div className="skill-node-label">{skill.title}</div>
    </div>
  );
}
