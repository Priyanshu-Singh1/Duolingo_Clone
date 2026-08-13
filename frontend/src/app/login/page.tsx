'use client';

import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import { useUser } from '@/context/UserContext';
import { sounds } from '@/lib/sound';
import { MascotDuo } from '@/components/MascotDuo';
import confetti from 'canvas-confetti';

export default function LoginPage() {
  const router = useRouter();
  const { login, register, user } = useUser();

  const [mode, setMode] = useState<'login' | 'register'>('login');
  const [username, setUsername] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [learningGoal, setLearningGoal] = useState('50');

  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setErrorMsg(null);
    setLoading(true);

    if (mode === 'login') {
      if (!username.trim() || !password) {
        setErrorMsg('Please fill in both fields.');
        setLoading(false);
        sounds.playIncorrect();
        return;
      }

      const res = await login({
        username_or_email: username.trim(),
        password,
      });

      if (res.success) {
        sounds.playCorrect();
        confetti({ particleCount: 30, spread: 60 });
        router.push('/');
      } else {
        sounds.playIncorrect();
        setErrorMsg(res.message || 'Login failed. Please check your credentials.');
      }
    } else {
      if (!username.trim() || !email.trim() || !password) {
        setErrorMsg('Please fill in all registration fields.');
        setLoading(false);
        sounds.playIncorrect();
        return;
      }

      const res = await register({
        username: username.trim(),
        email: email.trim(),
        password,
      });

      if (res.success) {
        sounds.playCorrect();
        confetti({ particleCount: 50, spread: 70 });
        router.push('/');
      } else {
        sounds.playIncorrect();
        setErrorMsg(res.message || 'Registration failed. Try a different username or email.');
      }
    }
    setLoading(false);
  };

  const handleDemoLogin = async () => {
    setErrorMsg(null);
    setLoading(true);
    sounds.playClick();
    const res = await login({
      username_or_email: 'learner',
      password: 'password123',
    });
    if (res.success) {
      sounds.playCorrect();
      router.push('/');
    } else {
      setErrorMsg('Demo login failed. Make sure backend is running.');
    }
    setLoading(false);
  };

  return (
    <div
      style={{
        minHeight: '80vh',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        padding: '24px',
      }}
    >
      <div
        className="panel-card"
        style={{
          maxWidth: '460px',
          width: '100%',
          padding: '32px 28px',
          borderRadius: '24px',
          boxShadow: '0 8px 24px rgba(0,0,0,0.06)',
          textAlign: 'center',
        }}
      >
        {/* Animated Duo Header */}
        <MascotDuo mood={mode === 'login' ? 'happy' : 'excited'} size={100} />

        <h1
          style={{
            fontSize: '26px',
            fontWeight: 900,
            color: 'var(--eel)',
            margin: '12px 0 4px',
          }}
        >
          {mode === 'login' ? 'Welcome Back!' : 'Create Your Profile'}
        </h1>
        <p style={{ fontSize: '14px', color: 'var(--wolf)', fontWeight: 600, marginBottom: '24px' }}>
          {mode === 'login'
            ? 'Log in to continue your Spanish streak.'
            : 'Join millions learning languages for free on Duolingo!'}
        </p>

        {/* Tab Toggle */}
        <div
          style={{
            display: 'flex',
            background: 'var(--polar)',
            padding: '4px',
            borderRadius: '12px',
            marginBottom: '20px',
            border: '2px solid var(--border)',
          }}
        >
          <button
            type="button"
            style={{
              flex: 1,
              padding: '10px',
              borderRadius: '8px',
              fontWeight: 800,
              fontSize: '14px',
              background: mode === 'login' ? 'white' : 'transparent',
              color: mode === 'login' ? 'var(--eel)' : 'var(--wolf)',
              boxShadow: mode === 'login' ? '0 2px 4px rgba(0,0,0,0.08)' : 'none',
              border: 'none',
              cursor: 'pointer',
              transition: 'all 0.15s',
            }}
            onClick={() => {
              sounds.playClick();
              setMode('login');
              setErrorMsg(null);
            }}
          >
            LOG IN
          </button>
          <button
            type="button"
            style={{
              flex: 1,
              padding: '10px',
              borderRadius: '8px',
              fontWeight: 800,
              fontSize: '14px',
              background: mode === 'register' ? 'white' : 'transparent',
              color: mode === 'register' ? 'var(--eel)' : 'var(--wolf)',
              boxShadow: mode === 'register' ? '0 2px 4px rgba(0,0,0,0.08)' : 'none',
              border: 'none',
              cursor: 'pointer',
              transition: 'all 0.15s',
            }}
            onClick={() => {
              sounds.playClick();
              setMode('register');
              setErrorMsg(null);
            }}
          >
            SIGN UP
          </button>
        </div>

        {errorMsg && (
          <div
            style={{
              background: 'var(--red-light)',
              border: '2px solid var(--red)',
              color: 'var(--red-dark)',
              padding: '10px 14px',
              borderRadius: '12px',
              fontSize: '13px',
              fontWeight: 700,
              marginBottom: '16px',
              textAlign: 'left',
            }}
          >
            ⚠️ {errorMsg}
          </div>
        )}

        {/* Auth Form */}
        <form onSubmit={handleSubmit} style={{ display: 'flex', flexDirection: 'column', gap: '14px' }}>
          <div style={{ textAlign: 'left' }}>
            <label style={{ fontSize: '12px', fontWeight: 800, color: 'var(--wolf)', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
              Username or Email
            </label>
            <input
              type="text"
              placeholder="e.g. learner or learner@duolingo.com"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              className="type-answer-input"
              style={{ height: '48px', fontSize: '15px', marginTop: '4px' }}
              required
            />
          </div>

          {mode === 'register' && (
            <div style={{ textAlign: 'left' }}>
              <label style={{ fontSize: '12px', fontWeight: 800, color: 'var(--wolf)', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
                Email Address
              </label>
              <input
                type="email"
                placeholder="name@example.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                className="type-answer-input"
                style={{ height: '48px', fontSize: '15px', marginTop: '4px' }}
                required
              />
            </div>
          )}

          <div style={{ textAlign: 'left' }}>
            <label style={{ fontSize: '12px', fontWeight: 800, color: 'var(--wolf)', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
              Password
            </label>
            <input
              type="password"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="type-answer-input"
              style={{ height: '48px', fontSize: '15px', marginTop: '4px' }}
              required
            />
          </div>

          {mode === 'register' && (
            <div style={{ textAlign: 'left' }}>
              <label style={{ fontSize: '12px', fontWeight: 800, color: 'var(--wolf)', textTransform: 'uppercase', letterSpacing: '0.5px' }}>
                Daily Learning Commitment
              </label>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '8px', marginTop: '6px' }}>
                {[
                  { label: 'Casual', xp: '20' },
                  { label: 'Regular', xp: '50' },
                  { label: 'Serious', xp: '100' },
                  { label: 'Intense', xp: '150' },
                ].map((item) => (
                  <button
                    key={item.xp}
                    type="button"
                    className={`btn btn-sm ${learningGoal === item.xp ? 'btn-green' : 'btn-ghost'}`}
                    onClick={() => setLearningGoal(item.xp)}
                    style={{ fontSize: '12px', padding: '6px 8px' }}
                  >
                    {item.label} ({item.xp} XP)
                  </button>
                ))}
              </div>
            </div>
          )}

          <button
            type="submit"
            className="btn btn-green btn-full btn-lg"
            disabled={loading}
            style={{ marginTop: '8px' }}
          >
            {loading
              ? 'Please wait...'
              : mode === 'login'
              ? 'LOG IN'
              : 'CREATE ACCOUNT'}
          </button>
        </form>

        {/* Divider */}
        <div
          style={{
            display: 'flex',
            alignItems: 'center',
            gap: '12px',
            margin: '20px 0',
            color: 'var(--hare)',
            fontSize: '13px',
            fontWeight: 700,
          }}
        >
          <div style={{ flex: 1, height: '1px', background: 'var(--border)' }} />
          <span>OR</span>
          <div style={{ flex: 1, height: '1px', background: 'var(--border)' }} />
        </div>

        {/* 1-Click Demo Login */}
        <button
          type="button"
          className="btn btn-blue btn-full"
          onClick={handleDemoLogin}
          disabled={loading}
        >
          ⚡ 1-Click Demo Login (learner)
        </button>

        <p style={{ fontSize: '12px', color: 'var(--wolf)', marginTop: '20px', lineHeight: 1.5 }}>
          By signing in to Duolingo, you agree to our Terms and Privacy Policy.
        </p>
      </div>
    </div>
  );
}
