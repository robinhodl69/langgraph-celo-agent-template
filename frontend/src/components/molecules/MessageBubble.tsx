import React from 'react';
import styles from './MessageBubble.module.css';

interface MessageBubbleProps {
  text: string;
  isUser: boolean;
  author: string;
}

export const MessageBubble: React.FC<MessageBubbleProps> = ({ 
  text, 
  isUser, 
  author 
}) => {
  const bubbleClass = isUser 
    ? `${styles.messageBubble} ${styles.user}` 
    : `${styles.messageBubble} ${styles.agent}`;

  // Function to convert markdown-style links to HTML
  const renderTextWithLinks = (text: string) => {
    // Regex to find [text](url) pattern
    const linkRegex = /\[([^\]]+)\]\(([^)]+)\)/g;
    
    // Split text by links and create elements
    const parts: (string | React.ReactElement)[] = [];
    let lastIndex = 0;
    let match;
    
    while ((match = linkRegex.exec(text)) !== null) {
      // Add text before the link
      if (match.index > lastIndex) {
        parts.push(text.substring(lastIndex, match.index));
      }
      
      // Add the link
      parts.push(
        <a
          key={match.index}
          href={match[2]}
          target="_blank"
          rel="noopener noreferrer"
          className={styles.messageLink}
        >
          {match[1]}
        </a>
      );
      
      lastIndex = match.index + match[0].length;
    }
    
    // Add remaining text
    if (lastIndex < text.length) {
      parts.push(text.substring(lastIndex));
    }
    
    return parts.length > 0 ? parts : [text];
  };

  return (
    <div className={bubbleClass}>
      <div className={styles.messageAuthor}>{author}</div>
      <div className={styles.messageContent}>
        {renderTextWithLinks(text).map((part, index) => (
          <React.Fragment key={index}>{part}</React.Fragment>
        ))}
      </div>
    </div>
  );
};