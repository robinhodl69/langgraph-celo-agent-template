import React from 'react';
import styles from './NavItem.module.css';

interface NavItemProps {
  href: string;
  label: string;
}

export const NavItem: React.FC<NavItemProps> = ({ href, label }) => {
  return (
    <a 
      href={href} 
      className={styles.navItem}
      target={href.startsWith('http') ? '_blank' : '_self'}
      rel={href.startsWith('http') ? 'noopener noreferrer' : undefined}
    >
      {label}
    </a>
  );
};
