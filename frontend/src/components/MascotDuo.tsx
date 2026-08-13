'use client';

import React from 'react';

interface MascotDuoProps {
  mood?: 'happy' | 'excited' | 'thinking' | 'sad' | 'streak';
  size?: number;
  className?: string;
}

export function MascotDuo({ mood = 'happy', size = 120, className = '' }: MascotDuoProps) {
  return (
    <div
      className={`mascot-duo-container ${className}`}
      style={{
        width: size,
        height: size,
        display: 'inline-flex',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      <svg
        width={size}
        height={size}
        viewBox="0 0 160 160"
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
        style={{
          filter: 'drop-shadow(0 4px 6px rgba(0,0,0,0.1))',
          transform: mood === 'excited' ? 'scale(1.05)' : 'none',
          transition: 'transform 0.3s ease',
        }}
      >
        {/* Glow / aura if streak or excited */}
        {mood === 'streak' && (
          <circle cx="80" cy="80" r="70" fill="rgba(255, 150, 0, 0.15)" />
        )}
        {mood === 'excited' && (
          <circle cx="80" cy="80" r="70" fill="rgba(88, 204, 2, 0.15)" />
        )}

        {/* Feet */}
        <ellipse cx="62" cy="142" rx="14" ry="7" fill="#F49000" />
        <ellipse cx="98" cy="142" rx="14" ry="7" fill="#F49000" />
        <ellipse cx="58" cy="142" rx="10" ry="5" fill="#FFC200" />
        <ellipse cx="94" cy="142" rx="10" ry="5" fill="#FFC200" />

        {/* Body (Feather Green) */}
        <path
          d="M80 18C44 18 28 46 28 88C28 124 48 140 80 140C112 140 132 124 132 88C132 46 116 18 80 18Z"
          fill="#58CC02"
        />

        {/* Belly / Face Mask (Light Mask Green) */}
        <path
          d="M80 34C54 34 42 54 42 90C42 120 58 132 80 132C102 132 118 120 118 90C118 54 106 34 80 34Z"
          fill="#89E219"
        />

        {/* Wings */}
        {mood === 'excited' ? (
          <>
            {/* Left wing up */}
            <path
              d="M32 75C20 60 10 50 15 35C20 20 38 45 42 62L32 75Z"
              fill="#43C000"
            />
            {/* Right wing up */}
            <path
              d="M128 75C140 60 150 50 145 35C140 20 122 45 118 62L128 75Z"
              fill="#43C000"
            />
          </>
        ) : mood === 'sad' ? (
          <>
            {/* Wings drooped */}
            <path
              d="M32 90C22 105 18 120 24 125C30 130 38 115 40 100L32 90Z"
              fill="#43C000"
            />
            <path
              d="M128 90C138 105 142 120 136 125C130 130 122 115 120 100L128 90Z"
              fill="#43C000"
            />
          </>
        ) : (
          <>
            {/* Normal / Waving wings */}
            <path
              d="M30 75C18 85 14 102 24 112C34 108 40 92 40 80L30 75Z"
              fill="#43C000"
            />
            <path
              d="M130 75C142 85 146 102 136 112C126 108 120 92 120 80L130 75Z"
              fill="#43C000"
            />
          </>
        )}

        {/* Eyes Outer White */}
        <circle cx="58" cy="70" r="18" fill="#FFFFFF" />
        <circle cx="102" cy="70" r="18" fill="#FFFFFF" />

        {/* Pupils & Eye Expressions */}
        {mood === 'sad' ? (
          <>
            <circle cx="58" cy="74" r="9" fill="#4B4B4B" />
            <circle cx="102" cy="74" r="9" fill="#4B4B4B" />
            <circle cx="61" cy="71" r="3" fill="#FFFFFF" />
            <circle cx="105" cy="71" r="3" fill="#FFFFFF" />
            {/* Tear */}
            <path
              d="M50 82C48 88 44 95 50 98C56 95 52 88 50 82Z"
              fill="#1CB0F6"
            />
          </>
        ) : mood === 'thinking' ? (
          <>
            <circle cx="54" cy="66" r="9" fill="#4B4B4B" />
            <circle cx="98" cy="66" r="9" fill="#4B4B4B" />
            <circle cx="56" cy="63" r="3" fill="#FFFFFF" />
            <circle cx="100" cy="63" r="3" fill="#FFFFFF" />
          </>
        ) : (
          <>
            <circle cx="60" cy="70" r="10" fill="#4B4B4B" />
            <circle cx="100" cy="70" r="10" fill="#4B4B4B" />
            <circle cx="63" cy="66" r="3.5" fill="#FFFFFF" />
            <circle cx="103" cy="66" r="3.5" fill="#FFFFFF" />
          </>
        )}

        {/* Beak / Mouth */}
        {mood === 'happy' || mood === 'excited' || mood === 'streak' ? (
          <>
            <path
              d="M68 84C68 84 80 100 92 84C88 94 72 94 68 84Z"
              fill="#FFC200"
            />
            <path
              d="M72 84C72 84 80 94 88 84C85 90 75 90 72 84Z"
              fill="#F49000"
            />
            <ellipse cx="80" cy="81" rx="14" ry="8" fill="#FFC200" />
            <path
              d="M74 81C74 85 80 88 86 81"
              stroke="#B66E28"
              strokeWidth="2"
              strokeLinecap="round"
            />
          </>
        ) : mood === 'sad' ? (
          <>
            <ellipse cx="80" cy="86" rx="12" ry="7" fill="#FFC200" />
            <path
              d="M72 88C76 83 84 83 88 88"
              stroke="#B66E28"
              strokeWidth="2"
              strokeLinecap="round"
            />
          </>
        ) : (
          <>
            <ellipse cx="80" cy="82" rx="13" ry="7" fill="#FFC200" />
            <line x1="72" y1="82" x2="88" y2="82" stroke="#B66E28" strokeWidth="2" strokeLinecap="round" />
          </>
        )}

        {/* Eyebrows (feather style) */}
        {mood === 'sad' ? (
          <>
            <path d="M44 54C50 58 64 62 70 62" stroke="#43C000" strokeWidth="4" strokeLinecap="round" />
            <path d="M116 54C110 58 96 62 90 62" stroke="#43C000" strokeWidth="4" strokeLinecap="round" />
          </>
        ) : mood === 'thinking' ? (
          <>
            <path d="M44 56C52 50 64 56 68 60" stroke="#43C000" strokeWidth="4" strokeLinecap="round" />
            <path d="M92 60C96 56 108 50 116 56" stroke="#43C000" strokeWidth="4" strokeLinecap="round" />
          </>
        ) : (
          <>
            <path d="M46 52C54 48 64 50 70 56" stroke="#43C000" strokeWidth="4" strokeLinecap="round" />
            <path d="M114 52C106 48 96 50 90 56" stroke="#43C000" strokeWidth="4" strokeLinecap="round" />
          </>
        )}

        {/* Streak Flame in wing if mood === 'streak' */}
        {mood === 'streak' && (
          <g transform="translate(110, 20) scale(0.6)">
            <path
              d="M25 0C25 0 35 15 35 28C35 42 22 55 10 45C5 38 7 28 12 20C12 20 10 25 15 25C20 25 25 15 25 0Z"
              fill="#FF9600"
            />
            <path
              d="M22 12C22 12 28 20 28 28C28 36 20 44 14 36C11 31 12 24 15 20C15 20 14 24 17 24C20 24 22 18 22 12Z"
              fill="#FFC800"
            />
          </g>
        )}
      </svg>
    </div>
  );
}
