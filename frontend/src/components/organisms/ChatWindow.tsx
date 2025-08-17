import React, { useEffect, useRef } from 'react';
import { MessageBubble } from '../molecules/MessageBubble';
import { MessageInput } from '../molecules/MessageInput';
import { MessageCircle } from 'lucide-react';
import styles from './ChatWindow.module.css';

interface Message {
  id: string;
  author: string;
  text: string;
  isUser: boolean;
}

interface ChatWindowProps {
  messages: Message[];
  inputValue: string;
  onInputChange: (value: string) => void;
  onSend: () => void;
  loading?: boolean;
}

export const ChatWindow: React.FC<ChatWindowProps> = ({ 
  messages, 
  inputValue, 
  onInputChange, 
  onSend,
  loading = false 
}) => {
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages.length]);

  return (
    <div className={styles.chatWindow}>
      {/* Messages Area */}
      <div className={styles.messagesContainer}>
        {messages.length === 0 ? (
          <div className={styles.emptyState}>
            <MessageCircle className={styles.emptyStateIcon} />
            <h3 className={styles.emptyStateTitle}>Start a conversation</h3>
            <p className={styles.emptyStateDescription}>
              Ask me anything about Celo blockchain, send tokens, or check your balance.
            </p>
          </div>
        ) : (
          <>
            {messages.map((message) => (
              <MessageBubble
                key={message.id}
                author={message.author}
                text={message.text}
                isUser={message.isUser}
              />
            ))}
            <div ref={bottomRef} />
          </>
        )}
      </div>
      
      {/* Input Area - Fixed at bottom */}
      <div className={styles.inputArea}>
        <MessageInput
          value={inputValue}
          onChange={onInputChange}
          onSend={onSend}
          disabled={loading}
        />
      </div>
    </div>
  );
};
