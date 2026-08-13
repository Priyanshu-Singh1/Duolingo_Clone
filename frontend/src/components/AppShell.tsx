'use client';

import React from 'react';
import { usePathname } from 'next/navigation';
import { Sidebar } from '@/components/Sidebar';
import { MobileNav } from '@/components/MobileNav';
import { TopBar } from '@/components/TopBar';
import { RightPanel } from '@/components/RightPanel';
import { HeartRefillModal } from '@/components/HeartRefillModal';

export function AppShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const isLessonPage = pathname?.startsWith('/learn');

  if (isLessonPage) {
    return (
      <>
        {children}
        <HeartRefillModal />
      </>
    );
  }

  return (
    <div className="app-layout">
      {/* Desktop Fixed Sidebar */}
      <Sidebar />

      {/* Main Center Area */}
      <div className="main-content">
        <div className="main-inner">
          <div className="center-content">
            <TopBar />
            {children}
          </div>

          {/* Right Contextual Panel */}
          <RightPanel />
        </div>
      </div>

      {/* Mobile Bottom Bar */}
      <MobileNav />

      {/* Global Hearts Refill Modal */}
      <HeartRefillModal />
    </div>
  );
}
