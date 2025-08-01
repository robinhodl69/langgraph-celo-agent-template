// pages/Home.tsx
// Home page: displays the ChatBox component
import React from 'react';
import ChatBox from '../components/ChatBox';

export default function Home() {
  return (
    <main className="min-h-screen bg-gray-100 flex items-center justify-center">
      <ChatBox />
    </main>
  );
}
