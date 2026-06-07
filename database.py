import sqlite3
import os
import threading

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tech_updates.db")

class Database:
    _instance = None
    _lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super(Database, cls).__new__(cls)
                    cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self.conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        self._lock = threading.Lock()
        self._create_tables()
        self._seed_laws()

    def _create_tables(self):
        self.cursor.executescript('''
            CREATE TABLE IF NOT EXISTS news (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                content TEXT,
                url TEXT UNIQUE,
                image_url TEXT,
                source TEXT,
                category TEXT,
                country TEXT DEFAULT 'Global',
                published_at DATETIME,
                fetched_at DATETIME DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS laws (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                category TEXT,
                category_name TEXT,
                date_enacted TEXT,
                url TEXT UNIQUE,
                source TEXT,
                year TEXT,
                is_comprehensive INTEGER DEFAULT 0,
                fetched_at DATETIME DEFAULT CURRENT_TIMESTAMP
            );
            CREATE INDEX IF NOT EXISTS idx_news_category ON news(category);
            CREATE INDEX IF NOT EXISTS idx_news_published ON news(published_at);
            CREATE INDEX IF NOT EXISTS idx_news_country ON news(country);
            CREATE INDEX IF NOT EXISTS idx_laws_category ON laws(category);
            CREATE INDEX IF NOT EXISTS idx_laws_year ON laws(year);
            CREATE INDEX IF NOT EXISTS idx_laws_comprehensive ON laws(is_comprehensive);
        ''')
        self.conn.commit()

    def _seed_laws(self):
        """Seed the database with comprehensive Indian laws from config."""
        from config import ALL_INDIAN_LAWS, LAW_CATEGORIES
        count = 0
        for i, law in enumerate(ALL_INDIAN_LAWS):
            cat_name = LAW_CATEGORIES.get(law['category'], law['category'])
            # Use a unique URL based on index so UNIQUE constraint doesn't fail
            unique_url = f"seed://india_law/{i}/{law['category']}"
            try:
                self.cursor.execute('''
                    INSERT OR IGNORE INTO laws (title, description, category, category_name, date_enacted, url, source, year, is_comprehensive)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)
                ''', (
                    law['title'],
                    law['description'],
                    law['category'],
                    cat_name,
                    law.get('year', ''),
                    unique_url,
                    'India Code',
                    law.get('year', ''),
                ))
                if self.cursor.rowcount > 0:
                    count += 1
            except:
                pass
        if count > 0:
            self.conn.commit()
            print(f"Seeded {count} comprehensive Indian laws into database.")

    def insert_news(self, items):
        with self._lock:
            count = 0
            for item in items:
                try:
                    self.cursor.execute('''
                        INSERT OR IGNORE INTO news (title, description, content, url, image_url, source, category, country, published_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        item.get('title', ''),
                        item.get('description', ''),
                        item.get('content', ''),
                        item.get('url', ''),
                        item.get('image_url', ''),
                        item.get('source', ''),
                        item.get('category', ''),
                        item.get('country', 'Global'),
                        item.get('published_at', '')
                    ))
                    if self.cursor.rowcount > 0:
                        count += 1
                except Exception:
                    pass
            self.conn.commit()
            return count

    def insert_law(self, items):
        with self._lock:
            count = 0
            for item in items:
                try:
                    self.cursor.execute('''
                        INSERT OR IGNORE INTO laws (title, description, category, category_name, date_enacted, url, source, year)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        item.get('title', ''),
                        item.get('description', ''),
                        item.get('category', ''),
                        item.get('category_name', ''),
                        item.get('date_enacted', ''),
                        item.get('url', ''),
                        item.get('source', ''),
                        item.get('year', '')
                    ))
                    if self.cursor.rowcount > 0:
                        count += 1
                except Exception:
                    pass
            self.conn.commit()
            return count

    def get_news(self, category, limit=50, country=None):
        with self._lock:
            if country:
                self.cursor.execute('''
                    SELECT * FROM news WHERE category = ? AND country = ? ORDER BY published_at DESC LIMIT ?
                ''', (category, country, limit))
            else:
                self.cursor.execute('''
                    SELECT * FROM news WHERE category = ? ORDER BY published_at DESC LIMIT ?
                ''', (category, limit))
            return [dict(row) for row in self.cursor.fetchall()]

    def get_laws(self, category=None, year=None, comprehensive_only=False, limit=200):
        with self._lock:
            query = "SELECT * FROM laws WHERE 1=1"
            params = []
            if category:
                query += " AND category = ?"
                params.append(category)
            if year:
                query += " AND year = ?"
                params.append(year)
            if comprehensive_only:
                query += " AND is_comprehensive = 1"
            query += " ORDER BY year DESC, title ASC LIMIT ?"
            params.append(limit)
            self.cursor.execute(query, params)
            return [dict(row) for row in self.cursor.fetchall()]

    def get_laws_by_category(self, category_key, limit=200):
        with self._lock:
            self.cursor.execute('''
                SELECT * FROM laws WHERE category = ? ORDER BY year DESC, title ASC LIMIT ?
            ''', (category_key, limit))
            return [dict(row) for row in self.cursor.fetchall()]

    def get_all_comprehensive_laws(self, limit=300):
        with self._lock:
            self.cursor.execute('''
                SELECT * FROM laws WHERE is_comprehensive = 1 ORDER BY year DESC, title ASC LIMIT ?
            ''', (limit,))
            return [dict(row) for row in self.cursor.fetchall()]

    def get_law_categories(self):
        with self._lock:
            self.cursor.execute('''
                SELECT category, category_name, COUNT(*) as count 
                FROM laws 
                GROUP BY category 
                ORDER BY count DESC
            ''')
            return [dict(row) for row in self.cursor.fetchall()]

    def get_latest_timestamp(self, category):
        with self._lock:
            self.cursor.execute('''
                SELECT MAX(published_at) as latest FROM news WHERE category = ?
            ''', (category,))
            row = self.cursor.fetchone()
            return row['latest'] if row and row['latest'] else '2000-01-01T00:00:00'

    def close(self):
        self.conn.close()