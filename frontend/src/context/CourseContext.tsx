'use client';

import React, { createContext, useContext, useEffect, useState, useCallback } from 'react';
import { getCourses, CourseOut } from '@/lib/api';

interface CourseContextType {
  courses: CourseOut[];
  activeCourseId: number;
  activeCourse: CourseOut | null;
  setActiveCourseId: (id: number) => void;
  coursesLoading: boolean;
}

const CourseContext = createContext<CourseContextType | undefined>(undefined);

const STORAGE_KEY = 'duo_active_course_id';

export function CourseProvider({ children }: { children: React.ReactNode }) {
  const [courses, setCourses] = useState<CourseOut[]>([]);
  const [coursesLoading, setCoursesLoading] = useState(true);
  const [activeCourseId, setActiveCourseIdState] = useState<number>(() => {
    if (typeof window !== 'undefined') {
      const stored = localStorage.getItem(STORAGE_KEY);
      return stored ? parseInt(stored, 10) : 1;
    }
    return 1;
  });

  const setActiveCourseId = useCallback((id: number) => {
    setActiveCourseIdState(id);
    if (typeof window !== 'undefined') {
      localStorage.setItem(STORAGE_KEY, String(id));
    }
  }, []);

  useEffect(() => {
    getCourses()
      .then((data) => {
        setCourses(data);
        // If stored course id is invalid, fall back to first course
        if (data.length > 0 && !data.find((c) => c.id === activeCourseId)) {
          setActiveCourseId(data[0].id);
        }
      })
      .catch(() => {
        // Fallback courses list if backend is offline
        setCourses([
          { id: 1, name: 'Spanish',  flag_emoji: '🇪🇸', description: 'Learn Spanish from scratch', language_code: 'es' },
          { id: 2, name: 'French',   flag_emoji: '🇫🇷', description: 'Learn French from scratch',  language_code: 'fr' },
          { id: 3, name: 'German',   flag_emoji: '🇩🇪', description: 'Learn German from scratch',  language_code: 'de' },
          { id: 4, name: 'Japanese', flag_emoji: '🇯🇵', description: 'Learn Japanese essentials',  language_code: 'ja' },
          { id: 5, name: 'Hindi',    flag_emoji: '🇮🇳', description: 'Learn Hindi from scratch',   language_code: 'hi' },
        ]);
      })
      .finally(() => setCoursesLoading(false));
  }, [activeCourseId, setActiveCourseId]);

  const activeCourse = courses.find((c) => c.id === activeCourseId) ?? null;

  return (
    <CourseContext.Provider
      value={{
        courses,
        activeCourseId,
        activeCourse,
        setActiveCourseId,
        coursesLoading,
      }}
    >
      {children}
    </CourseContext.Provider>
  );
}

export function useCourse() {
  const context = useContext(CourseContext);
  if (!context) {
    throw new Error('useCourse must be used within a CourseProvider');
  }
  return context;
}
