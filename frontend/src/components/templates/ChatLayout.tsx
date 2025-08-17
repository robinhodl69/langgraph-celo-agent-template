import React from 'react';
import { Navbar } from '../organisms/Navbar';
import styles from './ChatLayout.module.css';

interface ChatLayoutProps {
  children: React.ReactNode;
}

export const ChatLayout: React.FC<ChatLayoutProps> = ({ children }) => {
  return (
    <div className={styles.chatLayout}>
      <Navbar />
      <main className={styles.chatLayoutMain}>
        {children}
      </main>
    </div>
  );
};