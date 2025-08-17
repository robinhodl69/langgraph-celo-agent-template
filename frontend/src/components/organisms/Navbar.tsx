import React from 'react';
import { Logo } from '../atoms/Logo';
import { NavList } from '../molecules/NavList';
import styles from './Navbar.module.css';

export const Navbar: React.FC = () => {
  return (
    <nav className={styles.navbar}>
      <div className={styles.navbarLeft}>
        <Logo />
      </div>
      
      <div className={styles.navbarCenter}>
        <h1 className={styles.navbarTitle}>Celo Agent</h1>
      </div>
      
      <div className={styles.navbarRight}>
        <NavList />
      </div>
    </nav>
  );
};
