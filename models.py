"""
Data models for the Organization Member Management System.
"""

from datetime import datetime
from typing import Optional


class User:
    """User model representing application users."""
    
    def __init__(self, user_id: int = None, username: str = "", password_hash: str = "", 
                 created_at: datetime = None, updated_at: datetime = None):
        """
        Initialize a User instance.
        
        Args:
            user_id: Unique identifier for the user
            username: Username for authentication
            password_hash: Hashed password
            created_at: Timestamp when user was created
            updated_at: Timestamp when user was last updated
        """
        self.user_id = user_id
        self.username = username
        self.password_hash = password_hash
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()

    def __repr__(self) -> str:
        """String representation of the User object."""
        return f"<User(id={self.user_id}, username='{self.username}')>"

    def to_dict(self) -> dict:
        """Convert User object to dictionary."""
        return {
            'user_id': self.user_id,
            'username': self.username,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }


class Member:
    """Member model representing organization members."""
    
    def __init__(self, member_id: int = None, nim: str = "", name: str = "", 
                 email: str = "", phone: str = "", department: str = "", 
                 position: str = "", join_date: datetime = None, 
                 created_at: datetime = None, updated_at: datetime = None):
        """
        Initialize a Member instance.
        
        Args:
            member_id: Unique identifier for the member
            nim: Student ID or member ID
            name: Full name of the member
            email: Email address of the member
            phone: Phone number of the member
            department: Department or major of the member
            position: Position in the organization
            join_date: Date when member joined the organization
            created_at: Timestamp when member was created
            updated_at: Timestamp when member was last updated
        """
        self.member_id = member_id
        self.nim = nim
        self.name = name
        self.email = email
        self.phone = phone
        self.department = department
        self.position = position
        self.join_date = join_date or datetime.now().date()
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()

    def __repr__(self) -> str:
        """String representation of the Member object."""
        return f"<Member(id={self.member_id}, nim='{self.nim}', name='{self.name}')>"

    def to_dict(self) -> dict:
        """Convert Member object to dictionary."""
        return {
            'member_id': self.member_id,
            'nim': self.nim,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'department': self.department,
            'position': self.position,
            'join_date': self.join_date.isoformat() if self.join_date else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }