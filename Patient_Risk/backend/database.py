import sqlite3
import json
from datetime import datetime
from config import Config

class Database:
    """SQLite database manager"""

    def __init__(self, db_path=None):
        self.db_path = db_path or Config.DATABASE_PATH
        self.init_db()

    def get_connection(self):
        """Get database connection"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_db(self):
        """Initialize database tables"""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Test Results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS test_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                test_type TEXT NOT NULL,
                score REAL NOT NULL,
                risk_level TEXT NOT NULL,
                input_data TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        ''')

        # Create demo user if doesn't exist
        cursor.execute("SELECT id FROM users WHERE email = ?", ('demo@neurorisk.ai',))
        if not cursor.fetchone():
            cursor.execute(
                "INSERT INTO users (name, email) VALUES (?, ?)",
                ('Demo User', 'demo@neurorisk.ai')
            )

        conn.commit()
        conn.close()

    def create_user(self, name, email):
        """Create new user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (name, email) VALUES (?, ?)",
                (name, email)
            )
            conn.commit()
            user_id = cursor.lastrowid
            return user_id
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()

    def get_user(self, user_id):
        """Get user by ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        user = cursor.fetchone()
        conn.close()
        return dict(user) if user else None

    def get_user_by_email(self, email):
        """Get user by email"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        conn.close()
        return dict(user) if user else None

    def save_test_result(self, user_id, test_type, score, risk_level, input_data=None):
        """Save test result"""
        conn = self.get_connection()
        cursor = conn.cursor()

        input_data_json = json.dumps(input_data) if input_data else None

        cursor.execute(
            """INSERT INTO test_results
               (user_id, test_type, score, risk_level, input_data)
               VALUES (?, ?, ?, ?, ?)""",
            (user_id, test_type, score, risk_level, input_data_json)
        )
        conn.commit()
        result_id = cursor.lastrowid
        conn.close()
        return result_id

    def get_user_history(self, user_id, limit=50):
        """Get user test history"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            """SELECT id, test_type, score, risk_level, timestamp
               FROM test_results
               WHERE user_id = ?
               ORDER BY timestamp DESC
               LIMIT ?""",
            (user_id, limit)
        )
        results = cursor.fetchall()
        conn.close()
        return [dict(row) for row in results]

    def get_test_result(self, result_id):
        """Get specific test result"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM test_results WHERE id = ?",
            (result_id,)
        )
        result = cursor.fetchone()
        conn.close()
        return dict(result) if result else None
