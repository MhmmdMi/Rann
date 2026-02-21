"""
Authentication system for the Organization Member Management System.
"""

from typing import Optional
from database import DatabaseManager
from models import User


class AuthManager:
    """Handles user authentication and session management."""
    
    def __init__(self, db_manager: DatabaseManager):
        """
        Initialize the authentication manager.
        
        Args:
            db_manager: Database manager instance
        """
        self.db_manager = db_manager
        self.current_user: Optional[User] = None
    
    def login(self, username: str, password: str) -> bool:
        """
        Authenticate user credentials.
        
        Args:
            username: User's username
            password: User's password
            
        Returns:
            True if authentication successful, False otherwise
        """
        user = self.db_manager.authenticate_user(username, password)
        if user:
            self.current_user = user
            return True
        return False
    
    def logout(self):
        """Log out the current user."""
        self.current_user = None
    
    def is_logged_in(self) -> bool:
        """
        Check if a user is currently logged in.
        
        Returns:
            True if user is logged in, False otherwise
        """
        return self.current_user is not None
    
    def get_current_user(self) -> Optional[User]:
        """
        Get the currently logged in user.
        
        Returns:
            Current user object if logged in, None otherwise
        """
        return self.current_user
    
    def change_password(self, old_password: str, new_password: str) -> bool:
        """
        Change the current user's password.
        
        Args:
            old_password: Current password
            new_password: New password
            
        Returns:
            True if password changed successfully, False otherwise
        """
        if not self.current_user:
            return False
        
        # Verify old password
        if not self.db_manager.verify_password(old_password, self.current_user.password_hash):
            return False
        
        # Update password in database
        success = self.db_manager.update_user(
            self.current_user.user_id,
            password=new_password
        )
        
        if success:
            # Update current user object
            self.current_user = self.db_manager.authenticate_user(
                self.current_user.username, new_password
            )
        
        return success
    
    def create_new_user(self, username: str, password: str) -> bool:
        """
        Create a new user account.
        
        Args:
            username: New user's username
            password: New user's password
            
        Returns:
            True if user created successfully, False otherwise
        """
        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters long")
        
        return self.db_manager.create_user(username, password)