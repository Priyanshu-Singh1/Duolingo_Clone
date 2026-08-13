'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { sounds } from '@/lib/sound';

export function MobileNav() {
  const pathname = usePathname();

  const navItems = [
    { href: '/', label: 'Learn', icon: '🏠' },
    { href: '/leaderboard', label: 'Ranks', icon: '🏆' },
    { href: '/quests', label: 'Quests', icon: '🎯' },
    { href: '/shop', label: 'Shop', icon: '🛍️' },
    { href: '/profile', label: 'Profile', icon: '👤' },
  ];

  return (
    <nav className="mobile-nav">
      <div className="mobile-nav-items">
        {navItems.map((item) => {
          const isActive = pathname === item.href;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={`mobile-nav-item ${isActive ? 'active' : ''}`}
              onClick={() => sounds.playClick()}
            >
              <span className="mobile-nav-icon">{item.icon}</span>
              <span>{item.label}</span>
            </Link>
          );
        })}
      </div>
    </nav>
  );
}
