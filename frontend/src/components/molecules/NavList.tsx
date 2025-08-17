import React from 'react';
import { NavItem } from '../atoms/NavItem';
import styles from './NavList.module.css';

export const NavList: React.FC = () => {
  return (
    <ul className={styles.navList}>
      <li className={styles.navListItem}>
        <NavItem label="Docs" href="https://celo.org/" />
      </li>
      <li className={styles.navListItem}>
        <NavItem label="About" href="https://celo.org/" />
      </li>
    </ul>
  );
};
