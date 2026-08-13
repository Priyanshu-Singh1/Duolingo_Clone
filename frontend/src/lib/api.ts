// API client for communicating with the FastAPI backend

const DEFAULT_PORTS = ['8001', '8000'];
let activePort = process.env.NEXT_PUBLIC_API_PORT || '8001';

const getApiBase = () => {
  if (process.env.NEXT_PUBLIC_API_URL) return process.env.NEXT_PUBLIC_API_URL;
  return `http://127.0.0.1:${activePort}`;
};

export function getAuthToken(): string | null {
  if (typeof window === 'undefined') return null;
  return localStorage.getItem('duo_auth_token');
}

export function setAuthToken(token: string | null) {
  if (typeof window === 'undefined') return;
  if (token) {
    localStorage.setItem('duo_auth_token', token);
  } else {
    localStorage.removeItem('duo_auth_token');
  }
}

async function fetchAPI<T>(path: string, options?: RequestInit): Promise<T> {
  const token = getAuthToken();
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
    ...(options?.headers as Record<string, string>),
  };

  if (token) {
    headers['Authorization'] = `Bearer ${token}`;
  }

  // Try active port, and fallback to other common port if network error
  for (const port of [activePort, ...DEFAULT_PORTS.filter(p => p !== activePort)]) {
    const base = process.env.NEXT_PUBLIC_API_URL || `http://127.0.0.1:${port}`;
    try {
      const res = await fetch(`${base}${path}`, {
        ...options,
        headers,
      });
      activePort = port; // Cache working port
      if (!res.ok) {
        const err = await res.text();
        throw new Error(`API error ${res.status}: ${err}`);
      }
      return await res.json();
    } catch (err: unknown) {
      if (err instanceof TypeError && err.message.includes('fetch')) {
        // Try next port in list
        continue;
      }
      throw err;
    }
  }

  throw new Error(`Cannot connect to backend on port 8001 or 8000. Please ensure FastAPI is running.`);
}

// ── Auth ─────────────────────────────────────────────────────────────────────
export interface RegisterData {
  username: string;
  email: string;
  password: string;
}

export interface LoginData {
  username_or_email: string;
  password: string;
}

export interface AuthResponse {
  token: string;
  user: User;
}

export function registerUser(data: RegisterData) {
  return fetchAPI<AuthResponse>('/api/auth/register', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

export function loginUser(data: LoginData) {
  return fetchAPI<AuthResponse>('/api/auth/login', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

// ── User ─────────────────────────────────────────────────────────────────────
export function getMe() {
  return fetchAPI<User>('/api/users/me');
}

export function updateMe(data: { daily_xp_goal?: number; avatar_url?: string }) {
  return fetchAPI<User>('/api/users/me', {
    method: 'PUT',
    body: JSON.stringify(data),
  });
}

// ── Course / Path ─────────────────────────────────────────────────────────────────────────────
export function getCourses() {
  return fetchAPI<CourseOut[]>('/api/courses');
}

export function getCoursePath(courseId: number = 1) {
  return fetchAPI<CourseWithPath>(`/api/courses/${courseId}/path`);
}

// ── Lessons ───────────────────────────────────────────────────────────────────
export function getSkillLesson(skillId: number) {
  return fetchAPI<LessonData>(`/api/skills/${skillId}/lessons`);
}

export function getLesson(lessonId: number) {
  return fetchAPI<LessonData>(`/api/lessons/${lessonId}`);
}

// ── Lesson Completion ─────────────────────────────────────────────────────────
export function completeLesson(data: CompleteLessonRequest) {
  return fetchAPI<CompleteLessonResponse>('/api/lessons/complete', {
    method: 'POST',
    body: JSON.stringify(data),
  });
}

// ── Hearts ────────────────────────────────────────────────────────────────────
export function refillHearts() {
  return fetchAPI<HeartsRefillResponse>('/api/users/me/hearts/refill', {
    method: 'POST',
  });
}

// ── Leaderboard ───────────────────────────────────────────────────────────────
export function getLeaderboard() {
  return fetchAPI<LeaderboardEntry[]>('/api/leaderboard');
}

// ── Streak ────────────────────────────────────────────────────────────────────
export function checkStreak() {
  return fetchAPI<StreakCheckResponse>('/api/users/me/streak/check', {
    method: 'POST',
  });
}

// ── Types ─────────────────────────────────────────────────────────────────────
export interface User {
  id: number;
  username: string;
  email: string;
  avatar_url: string;
  total_xp: number;
  current_streak: number;
  longest_streak: number;
  last_activity_date: string;
  hearts: number;
  gems: number;
  daily_xp_goal: number;
  today_xp: number;
  created_at: string;
}

export interface SkillProgress {
  lessons_completed: number;
  total_lessons: number;
  crown_level: number;
  is_completed: boolean;
  last_accuracy: number;
  accuracy?: number;
  attempts?: number;
  correct_answers?: number;
  current_level?: number;
  xp?: number;
}

export interface SkillData {
  id: number;
  title: string;
  icon_emoji: string;
  order_index: number;
  xp_per_lesson: number;
  is_checkpoint: boolean;
  total_lessons: number;
  is_locked: boolean;
  progress: SkillProgress;
}

export interface UnitData {
  id: number;
  title: string;
  description: string;
  order_index: number;
  color: string;
  guidebook_text: string;
  skills: SkillData[];
}

export interface CourseOut {
  id: number;
  name: string;
  flag_emoji: string;
  description: string;
  language_code: string;
}

export interface CourseWithPath {
  id: number;
  name: string;
  flag_emoji: string;
  description: string;
  language_code: string;
  units: UnitData[];
}

export interface Exercise {
  id: number;
  type: 'multiple_choice' | 'word_bank' | 'match_pairs' | 'fill_blank' | 'type_answer';
  order_index: number;
  difficulty: number;
  prompt: string;
  correct_answer: string;
  explanation: string;
  options: string[];
  word_bank: string[];
  pairs: Array<{ left: string; right: string }>;
  is_mistake_review?: boolean;
}

export interface LessonData {
  lesson_id: number;
  lesson_title: string;
  skill_title?: string;
  exercises: Exercise[];
  total_exercises: number;
  adaptive_level?: number;
  adaptive_level_name?: string;
  adaptive_reason?: string;
  skill_accuracy?: number;
}

export interface CompleteLessonRequest {
  lesson_id: number;
  score: number;
  hearts_lost: number;
  time_spent_seconds: number;
  correct_answers: number;
  total_questions: number;
  mistake_prompts?: string[];
}

export interface CompleteLessonResponse {
  xp_earned: number;
  total_xp: number;
  today_xp: number;
  hearts: number;
  gems: number;
  current_streak: number;
  skill_progress: SkillProgress;
  level_up: boolean;
  is_perfect: boolean;
  bonus_xp: number;
  adaptive_level?: number;
  adaptive_level_name?: string;
  difficulty_changed?: 'increased' | 'maintained' | 'decreased';
  skill_accuracy?: number;
  adaptive_message?: string;
}

export interface HeartsRefillResponse {
  hearts: number;
  gems: number;
  success: boolean;
  message: string;
}

export interface LeaderboardEntry {
  rank: number;
  username: string;
  avatar_url: string;
  total_xp: number;
  country_flag: string;
  current_streak: number;
  is_me: boolean;
}

export interface StreakCheckResponse {
  current_streak: number;
  is_new_day: boolean;
  streak_extended: boolean;
}
