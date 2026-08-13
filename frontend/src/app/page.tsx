'use client';

import React, { useEffect, useState } from 'react';
import { getCoursePath, CourseWithPath } from '@/lib/api';
import { useCourse } from '@/context/CourseContext';
import { UnitSection } from '@/components/UnitSection';
import { MascotDuo } from '@/components/MascotDuo';

const LANGUAGE_GREETINGS: Record<string, { welcome: string; subtitle: string }> = {
  es: { welcome: '¡Bienvenido a Español! 🇪🇸', subtitle: 'Master Spanish with bite-sized lessons, spaced repetition, and adaptive exercises.' },
  fr: { welcome: 'Bienvenue en Français! 🇫🇷', subtitle: 'Apprenez le français avec des leçons courtes, une répétition espacée et des exercices adaptatifs.' },
  hi: { welcome: 'हिंदी में आपका स्वागत है! 🇮🇳', subtitle: 'Learn Hindi with bite-sized lessons, Devanagari script, and real cultural context.' },
  de: { welcome: 'Willkommen auf Deutsch! 🇩🇪', subtitle: 'Lernen Sie Deutsch mit kurzen Lektionen, Spaced Repetition und adaptiven Übungen.' },
  ja: { welcome: 'ようこそ、日本語へ！🇯🇵',          subtitle: 'Learn Japanese greetings, food, and numbers with immersive bite-sized lessons.' },
};

export default function HomePage() {
  const { courses, activeCourseId, activeCourse, setActiveCourseId, coursesLoading } = useCourse();
  const [course, setCourse] = useState<CourseWithPath | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setLoading(true);
    setCourse(null);
    setError(null);
    getCoursePath(activeCourseId)
      .then((data) => {
        setCourse(data);
        setError(null);
      })
      .catch((err) => {
        console.error('Failed to load course path:', err);
        setError('Failed to load course path from server');
      })
      .finally(() => setLoading(false));
  }, [activeCourseId]);

  // Find the first unlocked skill that is not completed to be the "active" one
  let activeSkillId: number | null = null;
  if (course) {
    for (const unit of course.units) {
      for (const skill of unit.skills) {
        if (!skill.is_locked && !skill.progress.is_completed) {
          activeSkillId = skill.id;
          break;
        }
      }
      if (activeSkillId !== null) break;
    }
  }

  const lang = activeCourse?.language_code ?? 'es';
  const greeting = LANGUAGE_GREETINGS[lang] ?? LANGUAGE_GREETINGS['es'];

  return (
    <div>
      {/* ── Language Switcher ── */}
      <div className="lang-switcher-wrap">
        <div className="lang-switcher-label">Learning:</div>
        <div className="lang-switcher-row" role="tablist" aria-label="Select language">
          {coursesLoading
            ? [1, 2, 3, 4, 5].map((i) => (
                <div key={i} className="lang-pill lang-pill-skeleton" />
              ))
            : courses.map((c) => (
                <button
                  key={c.id}
                  id={`lang-pill-${c.id}`}
                  role="tab"
                  aria-selected={c.id === activeCourseId}
                  className={`lang-pill${c.id === activeCourseId ? ' lang-pill-active' : ''}`}
                  onClick={() => setActiveCourseId(c.id)}
                  title={c.name}
                >
                  <span className="lang-pill-flag">{c.flag_emoji}</span>
                  <span className="lang-pill-name">{c.name}</span>
                </button>
              ))}
        </div>
      </div>

      {/* Course Welcome Banner */}
      <div
        className="course-banner"
        style={{ '--banner-anim': `banner-in 0.35s ease` } as React.CSSProperties}
      >
        <MascotDuo mood="happy" size={64} />
        <div>
          <div style={{ fontSize: '18px', fontWeight: 900, color: 'var(--eel)' }}>
            {greeting.welcome}
          </div>
          <div style={{ fontSize: '14px', color: 'var(--wolf)', fontWeight: 600, marginTop: '4px' }}>
            {greeting.subtitle}
          </div>
        </div>
      </div>

      {/* Loading State */}
      {loading && (
        <div style={{ textAlign: 'center', padding: '48px 0' }}>
          <div className="loading-spinner" />
          <div style={{ fontWeight: 800, color: 'var(--wolf)', marginTop: '16px' }}>
            Loading {activeCourse?.name ?? ''} lessons…
          </div>
        </div>
      )}

      {/* Error State */}
      {!loading && (error || !course) && (
        <div className="error-state">
          <MascotDuo mood="sad" size={100} />
          <h2 style={{ fontSize: '20px', fontWeight: 800, marginTop: '16px' }}>
            Could not load the learning path
          </h2>
          <p style={{ color: 'var(--wolf)', marginTop: '8px' }}>
            Make sure the FastAPI backend is running at http://localhost:8000
          </p>
        </div>
      )}

      {/* Units & Skill Tree */}
      {!loading && course && course.units.map((unit) => (
        <UnitSection
          key={unit.id}
          unit={unit}
          activeSkillId={activeSkillId}
        />
      ))}
    </div>
  );
}
