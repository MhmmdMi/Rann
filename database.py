"""
Database operations for the Organization Member Management System.
"""

import sqlite3
import hashlib
import bcrypt
from typing import List, Optional
from datetime import datetime
from models import User, Member
from config import Config


class DatabaseManager:
    """Manages database connections and operations."""
    
    def __init__(self, db_path: str = None):
        """
        Initialize the database manager.
        
        Args:
            db_path: Path to the SQLite database file
        """
        self.db_path = db_path or Config.DATABASE_PATH
        self.init_db()
    
    def get_connection(self) -> sqlite3.Connection:
        """
        Get a database connection.
        
        Returns:
            SQLite database connection object
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    
    def init_db(self):
        """Initialize the database with required tables."""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Create users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create members table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS members (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nim TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    email TEXT,
                    phone TEXT,
                    department TEXT,
                    position TEXT,
                    join_date DATE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create trigger to update 'updated_at' field automatically
            cursor.execute("""
                CREATE TRIGGER IF NOT EXISTS update_user_timestamp
                AFTER UPDATE ON users
                BEGIN
                    UPDATE users SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
                END;
            """)
            
            cursor.execute("""
                CREATE TRIGGER IF NOT EXISTS update_member_timestamp
                AFTER UPDATE ON members
                BEGIN
                    UPDATE members SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
                END;
            """)
            
            # Check if admin user exists, if not create one
            cursor.execute("SELECT COUNT(*) FROM users WHERE username = ?", (Config.DEFAULT_ADMIN_USERNAME,))
            if cursor.fetchone()[0] == 0:
                # Hash the default admin password
                password_hash = self.hash_password(Config.DEFAULT_ADMIN_PASSWORD)
                
                # Insert the default admin user
                cursor.execute(
                    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    (Config.DEFAULT_ADMIN_USERNAME, password_hash)
                )
            
            conn.commit()
    
    def hash_password(self, password: str) -> str:
        """
        Hash a password using bcrypt.
        
        Args:
            password: Plain text password
            
        Returns:
            Hashed password string
        """
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    def verify_password(self, password: str, hashed: str) -> bool:
        """
        Verify a password against its hash.
        
        Args:
            password: Plain text password
            hashed: Hashed password to compare against
            
        Returns:
            True if password matches hash, False otherwise
        """
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    def authenticate_user(self, username: str, password: str) -> Optional[User]:
        """
        Authenticate a user with username and password.
        
        Args:
            username: Username to authenticate
            password: Password to authenticate
            
        Returns:
            User object if authentication successful, None otherwise
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, username, password_hash, created_at, updated_at FROM users WHERE username = ?",
                (username,)
            )
            row = cursor.fetchone()
            
            if row and self.verify_password(password, row['password_hash']):
                return User(
                    user_id=row['id'],
                    username=row['username'],
                    password_hash=row['password_hash'],
                    created_at=datetime.fromisoformat(row['created_at']),
                    updated_at=datetime.fromisoformat(row['updated_at'])
                )
        
        return None
    
    def create_user(self, username: str, password: str) -> bool:
        """
        Create a new user.
        
        Args:
            username: New user's username
            password: New user's password
            
        Returns:
            True if user created successfully, False otherwise
        """
        password_hash = self.hash_password(password)
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    (username, password_hash)
                )
                conn.commit()
                return True
        except sqlite3.IntegrityError:
            # Username already exists
            return False
    
    def update_user(self, user_id: int, username: str = None, password: str = None) -> bool:
        """
        Update user information.
        
        Args:
            user_id: ID of the user to update
            username: New username (optional)
            password: New password (optional)
            
        Returns:
            True if update successful, False otherwise
        """
        updates = []
        params = []
        
        if username:
            updates.append("username = ?")
            params.append(username)
        
        if password:
            password_hash = self.hash_password(password)
            updates.append("password_hash = ?")
            params.append(password_hash)
        
        if not updates:
            return False
        
        params.append(user_id)
        
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(
                    f"UPDATE users SET {', '.join(updates)} WHERE id = ?",
                    params
                )
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.Error:
            return False
    
    def delete_user(self, user_id: int) -> bool:
        """
        Delete a user.
        
        Args:
            user_id: ID of the user to delete
            
        Returns:
            True if deletion successful, False otherwise
        """
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.Error:
            return False
    
    def get_all_users(self) -> List[User]:
        """
        Get all users from the database.
        
        Returns:
            List of User objects
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, username, created_at, updated_at FROM users ORDER BY username")
            rows = cursor.fetchall()
            
            users = []
            for row in rows:
                users.append(User(
                    user_id=row['id'],
                    username=row['username'],
                    created_at=datetime.fromisoformat(row['created_at']),
                    updated_at=datetime.fromisoformat(row['updated_at'])
                ))
            
            return users
    
    def create_member(self, member: Member) -> bool:
        """
        Create a new member.
        
        Args:
            member: Member object to create
            
        Returns:
            True if member created successfully, False otherwise
        """
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO members (nim, name, email, phone, department, position, join_date)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    member.nim, member.name, member.email, member.phone,
                    member.department, member.position, member.join_date
                ))
                conn.commit()
                return True
        except sqlite3.IntegrityError:
            # NIM already exists
            return False
    
    def get_member_by_id(self, member_id: int) -> Optional[Member]:
        """
        Get a member by their ID.
        
        Args:
            member_id: ID of the member to retrieve
            
        Returns:
            Member object if found, None otherwise
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, nim, name, email, phone, department, position, join_date, created_at, updated_at
                FROM members WHERE id = ?
            """, (member_id,))
            row = cursor.fetchone()
            
            if row:
                return Member(
                    member_id=row['id'],
                    nim=row['nim'],
                    name=row['name'],
                    email=row['email'],
                    phone=row['phone'],
                    department=row['department'],
                    position=row['position'],
                    join_date=row['join_date'],
                    created_at=datetime.fromisoformat(row['created_at']),
                    updated_at=datetime.fromisoformat(row['updated_at'])
                )
        
        return None
    
    def get_member_by_nim(self, nim: str) -> Optional[Member]:
        """
        Get a member by their NIM.
        
        Args:
            nim: NIM of the member to retrieve
            
        Returns:
            Member object if found, None otherwise
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, nim, name, email, phone, department, position, join_date, created_at, updated_at
                FROM members WHERE nim = ?
            """, (nim,))
            row = cursor.fetchone()
            
            if row:
                return Member(
                    member_id=row['id'],
                    nim=row['nim'],
                    name=row['name'],
                    email=row['email'],
                    phone=row['phone'],
                    department=row['department'],
                    position=row['position'],
                    join_date=row['join_date'],
                    created_at=datetime.fromisoformat(row['created_at']),
                    updated_at=datetime.fromisoformat(row['updated_at'])
                )
        
        return None
    
    def get_all_members(self) -> List[Member]:
        """
        Get all members from the database.
        
        Returns:
            List of Member objects
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, nim, name, email, phone, department, position, join_date, created_at, updated_at
                FROM members ORDER BY name
            """)
            rows = cursor.fetchall()
            
            members = []
            for row in rows:
                members.append(Member(
                    member_id=row['id'],
                    nim=row['nim'],
                    name=row['name'],
                    email=row['email'],
                    phone=row['phone'],
                    department=row['department'],
                    position=row['position'],
                    join_date=row['join_date'],
                    created_at=datetime.fromisoformat(row['created_at']),
                    updated_at=datetime.fromisoformat(row['updated_at'])
                ))
            
            return members
    
    def update_member(self, member: Member) -> bool:
        """
        Update a member's information.
        
        Args:
            member: Member object with updated information
            
        Returns:
            True if update successful, False otherwise
        """
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE members
                    SET nim = ?, name = ?, email = ?, phone = ?, department = ?, position = ?, join_date = ?
                    WHERE id = ?
                """, (
                    member.nim, member.name, member.email, member.phone,
                    member.department, member.position, member.join_date, member.member_id
                ))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.Error:
            return False
    
    def delete_member(self, member_id: int) -> bool:
        """
        Delete a member.
        
        Args:
            member_id: ID of the member to delete
            
        Returns:
            True if deletion successful, False otherwise
        """
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("DELETE FROM members WHERE id = ?", (member_id,))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.Error:
            return False
    
    def search_members(self, query: str) -> List[Member]:
        """
        Search members by name, NIM, or other fields.
        
        Args:
            query: Search query string
            
        Returns:
            List of matching Member objects
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            search_pattern = f"%{query}%"
            cursor.execute("""
                SELECT id, nim, name, email, phone, department, position, join_date, created_at, updated_at
                FROM members
                WHERE nim LIKE ? OR name LIKE ? OR email LIKE ? OR department LIKE ?
                ORDER BY name
            """, (search_pattern, search_pattern, search_pattern, search_pattern))
            rows = cursor.fetchall()
            
            members = []
            for row in rows:
                members.append(Member(
                    member_id=row['id'],
                    nim=row['nim'],
                    name=row['name'],
                    email=row['email'],
                    phone=row['phone'],
                    department=row['department'],
                    position=row['position'],
                    join_date=row['join_date'],
                    created_at=datetime.fromisoformat(row['created_at']),
                    updated_at=datetime.fromisoformat(row['updated_at'])
                ))
            
            return members