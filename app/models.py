"""
PunLink - Database Models
SQLite database for URL storage
"""
import sqlite3
from datetime import datetime
from typing import Optional, Dict, List
import os


class Database:
    """Handle all database operations"""

    def __init__(self, db_path: str = "punlink.db"):
        """Initialize database connection"""
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        """Create tables if they don't exist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS urls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                slug TEXT UNIQUE NOT NULL,
                original_url TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                click_count INTEGER DEFAULT 0,
                url_type TEXT DEFAULT 'pun'
            )
        ''')

        # Create index on slug for faster lookups
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_slug ON urls(slug)
        ''')

        conn.commit()
        conn.close()

    def add_url(self, slug: str, original_url: str, url_type: str = 'pun') -> bool:
        """
        Add a new URL mapping

        Args:
            slug: The shortened/lengthened slug
            original_url: The original URL
            url_type: Type of URL (pun, long, short)

        Returns:
            True if successful, False if slug already exists
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            cursor.execute(
                'INSERT INTO urls (slug, original_url, url_type) VALUES (?, ?, ?)',
                (slug, original_url, url_type)
            )

            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            # Slug already exists
            return False

    def get_url(self, slug: str) -> Optional[str]:
        """
        Get original URL by slug and increment click count

        Args:
            slug: The slug to look up

        Returns:
            Original URL if found, None otherwise
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('SELECT original_url FROM urls WHERE slug = ?', (slug,))
        result = cursor.fetchone()

        if result:
            # Increment click count
            cursor.execute(
                'UPDATE urls SET click_count = click_count + 1 WHERE slug = ?',
                (slug,)
            )
            conn.commit()

        conn.close()
        return result[0] if result else None

    def get_all_slugs(self) -> set:
        """
        Get all existing slugs

        Returns:
            Set of all slugs in the database
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('SELECT slug FROM urls')
        results = cursor.fetchall()

        conn.close()
        return {row[0] for row in results}

    def get_stats(self) -> Dict:
        """
        Get database statistics

        Returns:
            Dictionary with various stats
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Total URLs
        cursor.execute('SELECT COUNT(*) FROM urls')
        total_urls = cursor.fetchone()[0]

        # Total clicks
        cursor.execute('SELECT SUM(click_count) FROM urls')
        total_clicks = cursor.fetchone()[0] or 0

        # Most clicked URLs
        cursor.execute('''
            SELECT slug, original_url, click_count, url_type
            FROM urls
            ORDER BY click_count DESC
            LIMIT 10
        ''')
        top_urls = [
            {
                'slug': row[0],
                'original_url': row[1],
                'clicks': row[2],
                'type': row[3]
            }
            for row in cursor.fetchall()
        ]

        # Recent URLs
        cursor.execute('''
            SELECT slug, original_url, created_at, url_type
            FROM urls
            ORDER BY created_at DESC
            LIMIT 10
        ''')
        recent_urls = [
            {
                'slug': row[0],
                'original_url': row[1],
                'created_at': row[2],
                'type': row[3]
            }
            for row in cursor.fetchall()
        ]

        # Count by type
        cursor.execute('''
            SELECT url_type, COUNT(*)
            FROM urls
            GROUP BY url_type
        ''')
        type_counts = {row[0]: row[1] for row in cursor.fetchall()}

        conn.close()

        return {
            'total_urls': total_urls,
            'total_clicks': total_clicks,
            'top_urls': top_urls,
            'recent_urls': recent_urls,
            'type_counts': type_counts
        }

    def get_url_info(self, slug: str) -> Optional[Dict]:
        """
        Get detailed info about a URL without incrementing click count

        Args:
            slug: The slug to look up

        Returns:
            Dictionary with URL info or None
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT slug, original_url, created_at, click_count, url_type
            FROM urls
            WHERE slug = ?
        ''', (slug,))
        result = cursor.fetchone()

        conn.close()

        if result:
            return {
                'slug': result[0],
                'original_url': result[1],
                'created_at': result[2],
                'click_count': result[3],
                'url_type': result[4]
            }
        return None
