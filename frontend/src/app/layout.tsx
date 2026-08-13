import type { Metadata } from 'next';
import './globals.css';
import { UserProvider } from '@/context/UserContext';
import { CourseProvider } from '@/context/CourseContext';
import { AppShell } from '@/components/AppShell';

export const metadata: Metadata = {
  title: 'Duolingo — The free, fun, and effective way to learn a language',
  description: 'Learn Spanish with bite-sized lessons, spaced repetition, interactive exercises, and gamified streaks.',
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
      </head>
      <body>
        <UserProvider>
          <CourseProvider>
            <AppShell>{children}</AppShell>
          </CourseProvider>
        </UserProvider>
      </body>
    </html>
  );
}
