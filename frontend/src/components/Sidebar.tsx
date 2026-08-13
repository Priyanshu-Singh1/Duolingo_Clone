'use client';

import React from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useUser } from '@/context/UserContext';
import { sounds } from '@/lib/sound';

export function Sidebar() {
  const pathname = usePathname();
  const { user } = useUser();

  const navItems = [
    { href: '/', label: 'Learn', icon: '🏠' },
    { href: '/leaderboard', label: 'Leaderboard', icon: '🏆' },
    { href: '/quests', label: 'Quests', icon: '🎯' },
    { href: '/shop', label: 'Shop', icon: '🛍️' },
    { href: '/profile', label: 'Profile', icon: '👤' },
  ];

  return (
    <aside className="sidebar">
      {/* Brand logo */}
      <Link href="/" className="sidebar-logo" onClick={() => sounds.playClick()}>
        <span style={{ fontSize: '28px' }}>🦉</span>
        <span className="sidebar-logo-text">duolingo</span>
      </Link>

      {/* Navigation list */}
      <nav className="sidebar-nav">
        {navItems.map((item) => {
          const isActive = pathname === item.href;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={`sidebar-item ${isActive ? 'active' : ''}`}
              onClick={() => sounds.playClick()}
            >
              <span className="sidebar-icon">{item.icon}</span>
              <span className="sidebar-label">{item.label}</span>
            </Link>
          );
        })}
      </nav>

      {/* Footer / User quick badge or Login button */}
      <div style={{ marginTop: 'auto', paddingTop: '16px', borderTop: '2px solid var(--border)', display: 'flex', flexDirection: 'column', gap: '8px' }}>
        {user ? (
          <>
            <Link
              href="/profile"
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: '12px',
                padding: '8px 12px',
                borderRadius: '12px',
                background: 'var(--polar)',
                textDecoration: 'none',
                color: 'inherit',
              }}
            >
              <div
                style={{
                  width: '36px',
                  height: '36px',
                  borderRadius: '50%',
                  background: 'var(--green-light)',
                  display: 'flex',
                  alignItems: 'center',
                  justifyContent: 'center',
                  fontWeight: '800',
                  color: 'var(--green-dark)',
                }}
              >
                {user.username.charAt(0).toUpperCase()}
              </div>
              <div style={{ minWidth: 0, flex: 1 }}>
                <div style={{ fontWeight: '800', fontSize: '14px', whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis' }}>
                  {user.username}
                </div>
                <div style={{ fontSize: '12px', color: 'var(--wolf)', fontWeight: '600' }}>
                  {user.total_xp} XP
                </div>
              </div>
            </Link>

            <Link
              href="/login"
              style={{
                fontSize: '12px',
                fontWeight: 700,
                color: 'var(--wolf)',
                textAlign: 'center',
                padding: '4px',
                textDecoration: 'none',
              }}
            >
              Switch Account / Log in
            </Link>
          </>
        ) : (
          <Link
            href="/login"
            className="btn btn-green btn-full btn-sm"
          >
            Log in / Sign up
          </Link>
        )}
      </div>
    </aside>
  );
}
