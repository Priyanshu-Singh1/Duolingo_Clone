'use client';

import React, { useState, useEffect } from 'react';
import { Exercise } from '@/lib/api';
import { sounds } from '@/lib/sound';

interface ExerciseMatchPairsProps {
  exercise: Exercise;
  onPairsComplete: (isComplete: boolean) => void;
}

interface TileItem {
  id: string;
  text: string;
  side: 'left' | 'right';
  pairId: number;
}

export function ExerciseMatchPairs({
  exercise,
  onPairsComplete,
}: ExerciseMatchPairsProps) {
  const [leftTiles, setLeftTiles] = useState<TileItem[]>([]);
  const [rightTiles, setRightTiles] = useState<TileItem[]>([]);
  const [selectedLeft, setSelectedLeft] = useState<TileItem | null>(null);
  const [selectedRight, setSelectedRight] = useState<TileItem | null>(null);
  const [matchedPairIds, setMatchedPairIds] = useState<number[]>([]);
  const [mismatched, setMismatched] = useState<boolean>(false);

  useEffect(() => {
    const rawPairs = exercise.pairs || [];
    const lefts: TileItem[] = rawPairs.map((p, i) => ({
      id: `l-${i}`,
      text: p.left,
      side: 'left',
      pairId: i,
    }));
    const rights: TileItem[] = rawPairs.map((p, i) => ({
      id: `r-${i}`,
      text: p.right,
      side: 'right',
      pairId: i,
    }));

    // Shuffle the right side
    const shuffledRights = [...rights].sort(() => Math.random() - 0.5);

    setLeftTiles(lefts);
    setRightTiles(shuffledRights);
    setSelectedLeft(null);
    setSelectedRight(null);
    setMatchedPairIds([]);
    setMismatched(false);
    onPairsComplete(false);
  }, [exercise, onPairsComplete]);

  const handleTileClick = (tile: TileItem) => {
    sounds.playClick();
    if (tile.side === 'left') {
      sounds.speakSpanish(tile.text);
    }

    if (tile.side === 'left') {
      if (selectedRight) {
        checkMatch(tile, selectedRight);
      } else {
        setSelectedLeft(tile);
      }
    } else {
      if (selectedLeft) {
        checkMatch(selectedLeft, tile);
      } else {
        setSelectedRight(tile);
      }
    }
  };

  const checkMatch = (left: TileItem, right: TileItem) => {
    if (left.pairId === right.pairId) {
      // Correct match
      sounds.playCorrect();
      const nextMatched = [...matchedPairIds, left.pairId];
      setMatchedPairIds(nextMatched);
      setSelectedLeft(null);
      setSelectedRight(null);
      setMismatched(false);

      if (nextMatched.length === (exercise.pairs || []).length) {
        onPairsComplete(true);
      }
    } else {
      // Mismatch
      sounds.playIncorrect();
      setMismatched(true);
      setSelectedLeft(left);
      setSelectedRight(right);
      setTimeout(() => {
        setSelectedLeft(null);
        setSelectedRight(null);
        setMismatched(false);
      }, 600);
    }
  };

  const totalPairs = (exercise.pairs || []).length;
  const matchedCount = matchedPairIds.length;

  return (
    <div style={{ width: '100%' }}>
      <div className="exercise-direction">Tap the matching pairs ({matchedCount}/{totalPairs})</div>
      <h1 className="exercise-prompt" style={{ marginBottom: '24px' }}>
        {exercise.prompt}
      </h1>

      <div className="match-pairs-grid">
        {/* Left Column */}
        <div className="match-column">
          {leftTiles.map((tile) => {
            const isMatched = matchedPairIds.includes(tile.pairId);
            const isSelected = selectedLeft?.id === tile.id;
            let status = '';
            if (isMatched) status = 'matched';
            else if (isSelected && mismatched) status = 'incorrect';
            else if (isSelected) status = 'selected';

            return (
              <button
                key={tile.id}
                type="button"
                className={`match-tile ${status}`}
                onClick={() => !isMatched && handleTileClick(tile)}
                disabled={isMatched}
              >
                {tile.text}
              </button>
            );
          })}
        </div>

        {/* Right Column */}
        <div className="match-column">
          {rightTiles.map((tile) => {
            const isMatched = matchedPairIds.includes(tile.pairId);
            const isSelected = selectedRight?.id === tile.id;
            let status = '';
            if (isMatched) status = 'matched';
            else if (isSelected && mismatched) status = 'incorrect';
            else if (isSelected) status = 'selected';

            return (
              <button
                key={tile.id}
                type="button"
                className={`match-tile ${status}`}
                onClick={() => !isMatched && handleTileClick(tile)}
                disabled={isMatched}
              >
                {tile.text}
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
}
