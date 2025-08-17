import React from 'react';
import { IconButton } from '../atoms/IconButton';
import { Send } from 'lucide-react';
import styles from './MessageInput.module.css';

interface MessageInputProps {
  value: string;
  onChange: (value: string) => void;
  onSend: () => void;
  disabled?: boolean;
}

export const MessageInput: React.FC<MessageInputProps> = ({
  value,
  onChange,
  onSend,
  disabled = false
}) => {
  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      onSend();
    }
  };

  const inputClass = disabled 
    ? `${styles.messageInput} ${styles.disabled}` 
    : styles.messageInput;

  return (
    <div className={inputClass}>
      <div className={styles.inputWrapper}>
        <textarea
          className={styles.textInput}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Type your message..."
          rows={1}
          disabled={disabled}
        />
      </div>
      <div className={styles.sendButton}>
        <IconButton
          onClick={onSend}
          disabled={!value.trim() || disabled}
          ariaLabel="Send message"
        >
          <Send size={20} />
        </IconButton>
      </div>
    </div>
  );
};