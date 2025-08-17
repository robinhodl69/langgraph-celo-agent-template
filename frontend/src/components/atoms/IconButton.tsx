import React from 'react';
import styles from './Button.module.css';

interface IconButtonProps {
  onClick: () => void;
  disabled?: boolean;
  ariaLabel: string;
  children: React.ReactNode;
}

export const IconButton: React.FC<IconButtonProps> = ({
  onClick,
  disabled = false,
  ariaLabel,
  children
}) => {
  return (
    <button
      className={styles.iconButton}
      onClick={onClick}
      disabled={disabled}
      aria-label={ariaLabel}
      type="button"
    >
      {children}
    </button>
  );
};
