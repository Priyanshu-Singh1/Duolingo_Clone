'use client';

import React, { createContext, useContext, useEffect, useState, useCallback } from 'react';
import {
  User,
  getMe,
  refillHearts as apiRefillHearts,
  checkStreak,
  loginUser,
  registerUser,
  getAuthToken,
  setAuthToken,
  LoginData,
  RegisterData,
} from '@/lib/api';

interface UserContextType {
  user: User | null;
  loading: boolean;
  error: string | null;
  refreshUser: () => Promise<void>;
  login: (data: LoginData) => Promise<{ success: boolean; message?: string }>;
  register: (data: RegisterData) => Promise<{ success: boolean; message?: string }>;
  logout: () => void;
  refillUserHearts: () => Promise<{ success: boolean; message: string }>;
  isRefillModalOpen: boolean;
  openRefillModal: () => void;
  closeRefillModal: () => void;
  soundEnabled: boolean;
  toggleSound: () => void;
}

const UserContext = createContext<UserContextType | undefined>(undefined);

export function UserProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [isRefillModalOpen, setIsRefillModalOpen] = useState(false);
  const [soundEnabled, setSoundEnabled] = useState(true);

  const refreshUser = useCallback(async () => {
    try {
      const data = await getMe();
      setUser(data);
      setError(null);
    } catch (err: unknown) {
      console.error('Failed to fetch user:', err);
      // If token is invalid/stale, clear it and try once more
      if (getAuthToken()) {
        setAuthToken(null);
        try {
          const fallbackData = await getMe();
          setUser(fallbackData);
          setError(null);
          return;
        } catch {
          // ignore
        }
      }
      // Fallback mock user if backend is spinning up or offline
      setUser((prev) => prev || {
        id: 1,
        username: 'learner',
        email: 'learner@duolingo.com',
        avatar_url: '',
        total_xp: 340,
        current_streak: 7,
        longest_streak: 14,
        last_activity_date: new Date().toISOString().split('T')[0],
        hearts: 5,
        gems: 650,
        daily_xp_goal: 50,
        today_xp: 20,
        created_at: new Date().toISOString(),
      });
      setError(err instanceof Error ? err.message : 'Unknown error');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    refreshUser();
    // Daily streak check
    checkStreak().catch(() => {});
  }, [refreshUser]);

  const login = async (data: LoginData) => {
    try {
      const res = await loginUser(data);
      setAuthToken(res.token);
      setUser(res.user);
      setError(null);
      return { success: true };
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'Login failed';
      return { success: false, message: msg };
    }
  };

  const register = async (data: RegisterData) => {
    try {
      const res = await registerUser(data);
      setAuthToken(res.token);
      setUser(res.user);
      setError(null);
      return { success: true };
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : 'Registration failed';
      return { success: false, message: msg };
    }
  };

  const logout = () => {
    setAuthToken(null);
    refreshUser();
  };

  const refillUserHearts = async () => {
    try {
      const res = await apiRefillHearts();
      if (res.success && user) {
        setUser({
          ...user,
          hearts: res.hearts,
          gems: res.gems,
        });
      }
      return res;
    } catch (err: unknown) {
      return {
        success: false,
        message: err instanceof Error ? err.message : 'Failed to refill hearts',
      };
    }
  };

  const toggleSound = () => {
    setSoundEnabled((prev) => !prev);
  };

  return (
    <UserContext.Provider
      value={{
        user,
        loading,
        error,
        refreshUser,
        login,
        register,
        logout,
        refillUserHearts,
        isRefillModalOpen,
        openRefillModal: () => setIsRefillModalOpen(true),
        closeRefillModal: () => setIsRefillModalOpen(false),
        soundEnabled,
        toggleSound,
      }}
    >
      {children}
    </UserContext.Provider>
  );
}

export function useUser() {
  const context = useContext(UserContext);
  if (!context) {
    throw new Error('useUser must be used within a UserProvider');
  }
  return context;
}
