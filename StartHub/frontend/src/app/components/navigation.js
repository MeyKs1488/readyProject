"use client"; // Обов'язково для використання хуків

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import styles from './navigation.module.css';

export function Navigation() {
    const pathname = usePathname();
    const isActive = (path) => pathname === path;

    return (
        <nav className={styles.nav}>
            <Link href="/profile">
                <button className={isActive('/profile') ? styles.activeB : styles.navB}>
                    Мій профіль
                </button>
            </Link>
            
            <Link href="/home">
                <button className={isActive('/home') ? styles.activeB : styles.navB}>
                    Головна
                </button>
            </Link>
            
            <Link href="/settings">
                <button className={isActive('/settings') ? styles.activeB : styles.navB}>
                    Про нас
                </button>
            </Link>
        </nav>
    );
}