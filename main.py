"""
Main application file for the Organization Member Management System.
"""

import tkinter as tk
import customtkinter as ctk
from typing import Optional
import sys
import os

# Add the workspace to the path to import our modules
sys.path.append(os.path.join(os.path.dirname(__file__)))

from database import DatabaseManager
from auth import AuthManager
from models import Member
from ui_components import (
    ModernButton, ModernEntry, ModernLabel, ModernFrame,
    MessageBox, ThemeSwitcher, DataTable, SearchBox
)
from config import Config
from utils import validate_email, validate_nim, validate_phone


class App:
    """Main application class."""
    
    def __init__(self):
        """Initialize the application."""
        # Set appearance mode and color theme
        ctk.set_appearance_mode(Config.DEFAULT_THEME)
        ctk.set_default_color_theme("blue")
        
        # Initialize database and auth managers
        self.db_manager = DatabaseManager()
        self.auth_manager = AuthManager(self.db_manager)
        
        # Create the main window
        self.root = ctk.CTk()
        self.root.title(Config.APP_NAME)
        self.root.geometry(f"{Config.WINDOW_WIDTH}x{Config.WINDOW_HEIGHT}")
        self.root.minsize(Config.WINDOW_WIDTH//2, Config.WINDOW_HEIGHT//2)
        
        # Configure grid weights for responsive design
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(0, weight=1)
        
        # Initialize UI elements
        self.login_frame: Optional[ctk.CTkFrame] = None
        self.main_frame: Optional[ctk.CTkFrame] = None
        self.members_frame: Optional[ctk.CTkFrame] = None
        self.add_edit_frame: Optional[ctk.CTkFrame] = None
        self.nav_frame: Optional[ctk.CTkFrame] = None
        
        # Data table for members
        self.members_table: Optional[DataTable] = None
        
        # Current member being edited
        self.current_member: Optional[Member] = None
        
        # Show login screen initially
        self.show_login_screen()
    
    def run(self):
        """Start the application."""
        self.root.mainloop()
    
    def show_login_screen(self):
        """Display the login screen."""
        # Clear the main window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Create login frame
        self.login_frame = ModernFrame(self.root)
        self.login_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        
        # Configure login frame grid
        self.login_frame.grid_columnconfigure(0, weight=1)
        self.login_frame.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6), weight=1)
        
        # App title
        title_label = ModernLabel(
            self.login_frame,
            text=Config.APP_NAME,
            font_size=24
        )
        title_label.grid(row=0, column=0, pady=(20, 10))
        
        # Username entry
        username_label = ModernLabel(self.login_frame, text="Username:")
        username_label.grid(row=1, column=0, sticky="w", padx=50, pady=(20, 5))
        
        self.username_entry = ModernEntry(
            self.login_frame,
            placeholder_text="Enter username"
        )
        self.username_entry.grid(row=2, column=0, sticky="ew", padx=50, pady=5)
        
        # Password entry
        password_label = ModernLabel(self.login_frame, text="Password:")
        password_label.grid(row=3, column=0, sticky="w", padx=50, pady=(20, 5))
        
        self.password_entry = ModernEntry(
            self.login_frame,
            placeholder_text="Enter password",
            show="*"
        )
        self.password_entry.grid(row=4, column=0, sticky="ew", padx=50, pady=5)
        
        # Login button
        login_button = ModernButton(
            self.login_frame,
            text="Login",
            command=self.handle_login
        )
        login_button.grid(row=5, column=0, pady=20)
        
        # Bind Enter key to login
        self.password_entry.bind('<Return>', lambda event: self.handle_login())
        
        # Focus on username field
        self.username_entry.focus()
    
    def handle_login(self):
        """Handle login button click."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            MessageBox.show_error("Login Error", "Please enter both username and password.")
            return
        
        if self.auth_manager.login(username, password):
            # Successful login, show main application
            self.show_main_application()
        else:
            MessageBox.show_error("Login Failed", "Invalid username or password.")
    
    def show_main_application(self):
        """Display the main application after successful login."""
        # Clear the login frame
        if self.login_frame:
            self.login_frame.destroy()
        
        # Create navigation frame
        self.create_navigation_bar()
        
        # Show members screen by default
        self.show_members_screen()
    
    def create_navigation_bar(self):
        """Create the navigation bar."""
        # Navigation frame
        self.nav_frame = ModernFrame(self.root, fg_color=("gray75", "gray25"))
        self.nav_frame.grid(row=0, column=0, sticky="nsew")
        self.nav_frame.grid_columnconfigure(0, weight=1)
        
        # Navigation buttons
        nav_buttons_frame = ModernFrame(self.nav_frame)
        nav_buttons_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=10)
        nav_buttons_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        
        # Members button
        members_btn = ModernButton(
            nav_buttons_frame,
            text="Members",
            command=self.show_members_screen
        )
        members_btn.grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        
        # Add member button
        add_btn = ModernButton(
            nav_buttons_frame,
            text="Add Member",
            command=self.show_add_member_screen
        )
        add_btn.grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        
        # Profile button
        profile_btn = ModernButton(
            nav_buttons_frame,
            text="Profile",
            command=self.show_profile_screen
        )
        profile_btn.grid(row=0, column=2, padx=5, pady=5, sticky="ew")
        
        # Logout button
        logout_btn = ModernButton(
            nav_buttons_frame,
            text="Logout",
            command=self.handle_logout,
            button_color="#e74c3c",
            hover_color="#c0392b"
        )
        logout_btn.grid(row=0, column=3, padx=5, pady=5, sticky="ew")
        
        # Theme switcher
        theme_switcher = ThemeSwitcher(
            self.nav_frame,
            command=lambda: None  # We'll implement theme switching later if needed
        )
        theme_switcher.grid(row=1, column=0, pady=10)
        
        # Welcome label
        welcome_label = ModernLabel(
            self.nav_frame,
            text=f"Welcome, {self.auth_manager.get_current_user().username}!",
            font_size=16
        )
        welcome_label.grid(row=2, column=0, pady=(0, 10))
    
    def handle_logout(self):
        """Handle logout button click."""
        if MessageBox.ask_yes_no("Confirm Logout", "Are you sure you want to log out?"):
            self.auth_manager.logout()
            self.show_login_screen()
    
    def show_members_screen(self):
        """Display the members management screen."""
        # Clear any existing main frames
        self.clear_main_frames()
        
        # Create main frame
        self.main_frame = ModernFrame(self.root)
        self.main_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(1, weight=1)
        
        # Screen title
        title_label = ModernLabel(
            self.main_frame,
            text="Organization Members",
            font_size=24
        )
        title_label.grid(row=0, column=0, pady=(10, 20))
        
        # Search box
        search_frame = ModernFrame(self.main_frame, fg_color="transparent")
        search_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        search_frame.grid_columnconfigure(0, weight=1)
        
        self.search_box = SearchBox(
            search_frame,
            placeholder_text="Search members by NIM, name, email, or department...",
            on_search=self.perform_search
        )
        self.search_box.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        
        # Search button (next to search box)
        search_btn = ModernButton(
            search_frame,
            text="Search",
            width=80,
            command=lambda: self.perform_search(self.search_box.get())
        )
        search_btn.grid(row=0, column=1)
        
        # Members table
        self.members_table = DataTable(
            self.main_frame,
            headers=["ID", "NIM", "Name", "Email", "Phone", "Department", "Position"],
            on_select=self.on_member_select
        )
        self.members_table.grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
        
        # Load all members
        self.load_members()
        
        # Action buttons
        action_frame = ModernFrame(self.main_frame, fg_color="transparent")
        action_frame.grid(row=3, column=0, pady=20)
        
        edit_btn = ModernButton(
            action_frame,
            text="Edit Selected",
            command=self.edit_selected_member,
            state="disabled"
        )
        edit_btn.grid(row=0, column=0, padx=5)
        
        delete_btn = ModernButton(
            action_frame,
            text="Delete Selected",
            command=self.delete_selected_member,
            button_color="#e74c3c",
            hover_color="#c0392b",
            state="disabled"
        )
        delete_btn.grid(row=0, column=1, padx=5)
        
        refresh_btn = ModernButton(
            action_frame,
            text="Refresh",
            command=self.load_members
        )
        refresh_btn.grid(row=0, column=2, padx=5)
        
        # Store references to action buttons for enabling/disabling
        self.edit_btn = edit_btn
        self.delete_btn = delete_btn
        
        # Bind selection to enable/disable buttons
        self.selected_member_id = None
    
    def on_member_select(self, row_index: int, row_data: tuple):
        """Handle member selection in the table."""
        self.selected_member_id = row_data[0]  # Assuming ID is the first column
        self.edit_btn.configure(state="normal")
        self.delete_btn.configure(state="normal")
    
    def load_members(self):
        """Load all members from the database."""
        members = self.db_manager.get_all_members()
        
        # Convert members to table data format
        table_data = []
        for member in members:
            table_data.append([
                member.member_id,
                member.nim,
                member.name,
                member.email,
                member.phone,
                member.department,
                member.position
            ])
        
        # Update the table
        if self.members_table:
            self.members_table.update_data(table_data)
        
        # Disable action buttons since no member is selected initially
        self.edit_btn.configure(state="disabled")
        self.delete_btn.configure(state="disabled")
        self.selected_member_id = None
    
    def perform_search(self, query: str):
        """Perform search operation."""
        if not query.strip():
            # If query is empty, load all members
            self.load_members()
            return
        
        members = self.db_manager.search_members(query)
        
        # Convert members to table data format
        table_data = []
        for member in members:
            table_data.append([
                member.member_id,
                member.nim,
                member.name,
                member.email,
                member.phone,
                member.department,
                member.position
            ])
        
        # Update the table
        if self.members_table:
            self.members_table.update_data(table_data)
        
        # Disable action buttons since no member is selected initially
        self.edit_btn.configure(state="disabled")
        self.delete_btn.configure(state="disabled")
        self.selected_member_id = None
    
    def edit_selected_member(self):
        """Edit the currently selected member."""
        if self.selected_member_id:
            member = self.db_manager.get_member_by_id(self.selected_member_id)
            if member:
                self.current_member = member
                self.show_add_edit_member_screen(is_edit=True)
    
    def delete_selected_member(self):
        """Delete the currently selected member."""
        if self.selected_member_id:
            # Find the member to show their name in the confirmation dialog
            member = self.db_manager.get_member_by_id(self.selected_member_id)
            if member:
                if MessageBox.ask_yes_no(
                    "Confirm Deletion",
                    f"Are you sure you want to delete member '{member.name}' (NIM: {member.nim})?"
                ):
                    if self.db_manager.delete_member(member.member_id):
                        MessageBox.show_info("Success", "Member deleted successfully!")
                        self.load_members()  # Refresh the member list
                    else:
                        MessageBox.show_error("Error", "Failed to delete member.")
    
    def show_add_member_screen(self):
        """Show the add member screen."""
        self.current_member = None
        self.show_add_edit_member_screen(is_edit=False)
    
    def show_add_edit_member_screen(self, is_edit: bool = False):
        """Display the add/edit member screen."""
        # Clear any existing main frames
        self.clear_main_frames()
        
        # Create main frame
        self.add_edit_frame = ModernFrame(self.root)
        self.add_edit_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        self.add_edit_frame.grid_columnconfigure(0, weight=1)
        
        # Screen title
        title = "Edit Member" if is_edit else "Add New Member"
        title_label = ModernLabel(
            self.add_edit_frame,
            text=title,
            font_size=24
        )
        title_label.grid(row=0, column=0, pady=(10, 20))
        
        # Form frame
        form_frame = ModernFrame(self.add_edit_frame, fg_color="transparent")
        form_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        form_frame.grid_columnconfigure(1, weight=1)
        
        # Define form fields
        fields = [
            ("NIM*", "nim_entry"),
            ("Full Name*", "name_entry"),
            ("Email", "email_entry"),
            ("Phone", "phone_entry"),
            ("Department", "department_entry"),
            ("Position", "position_entry"),
            ("Join Date (YYYY-MM-DD)*", "join_date_entry")
        ]
        
        # Create form entries
        self.entries = {}
        for i, (label, attr_name) in enumerate(fields):
            # Label
            lbl = ModernLabel(form_frame, text=label)
            lbl.grid(row=i, column=0, sticky="w", padx=(0, 10), pady=5)
            
            # Entry
            entry = ModernEntry(form_frame, placeholder_text=f"Enter {label.lower().replace('*', '').strip()}")
            entry.grid(row=i, column=1, sticky="ew", pady=5)
            
            # Store reference to the entry
            self.entries[attr_name] = entry
        
        # Populate fields if editing
        if is_edit and self.current_member:
            self.entries["nim_entry"].insert(0, self.current_member.nim)
            self.entries["nim_entry"].configure(state="readonly")  # NIM shouldn't be changed
            self.entries["name_entry"].insert(0, self.current_member.name)
            self.entries["email_entry"].insert(0, self.current_member.email or "")
            self.entries["phone_entry"].insert(0, self.current_member.phone or "")
            self.entries["department_entry"].insert(0, self.current_member.department or "")
            self.entries["position_entry"].insert(0, self.current_member.position or "")
            self.entries["join_date_entry"].insert(0, str(self.current_member.join_date))
        
        # Action buttons
        button_frame = ModernFrame(self.add_edit_frame, fg_color="transparent")
        button_frame.grid(row=2, column=0, pady=30)
        
        save_btn = ModernButton(
            button_frame,
            text="Save Member",
            command=lambda: self.save_member(is_edit)
        )
        save_btn.grid(row=0, column=0, padx=5)
        
        cancel_btn = ModernButton(
            button_frame,
            text="Cancel",
            command=self.show_members_screen
        )
        cancel_btn.grid(row=0, column=1, padx=5)
    
    def save_member(self, is_edit: bool):
        """Save member data to the database."""
        # Get values from entries
        nim = self.entries["nim_entry"].get().strip()
        name = self.entries["name_entry"].get().strip()
        email = self.entries["email_entry"].get().strip()
        phone = self.entries["phone_entry"].get().strip()
        department = self.entries["department_entry"].get().strip()
        position = self.entries["position_entry"].get().strip()
        join_date = self.entries["join_date_entry"].get().strip()
        
        # Validation
        if not nim or not name or not join_date:
            MessageBox.show_error("Validation Error", "NIM, Name, and Join Date are required fields.")
            return
        
        if not validate_nim(nim):
            MessageBox.show_error("Validation Error", "Invalid NIM format. NIM should be alphanumeric (6-20 characters).")
            return
        
        if email and not validate_email(email):
            MessageBox.show_error("Validation Error", "Invalid email format.")
            return
        
        if phone and not validate_phone(phone):
            MessageBox.show_error("Validation Error", "Invalid phone number format.")
            return
        
        # Create member object
        member = Member(
            nim=nim,
            name=name,
            email=email if email else None,
            phone=phone if phone else None,
            department=department if department else None,
            position=position if position else None,
            join_date=join_date if join_date else None
        )
        
        if is_edit and self.current_member:
            # Update existing member
            member.member_id = self.current_member.member_id
            if self.db_manager.update_member(member):
                MessageBox.show_info("Success", "Member updated successfully!")
                self.show_members_screen()
            else:
                MessageBox.show_error("Error", "Failed to update member.")
        else:
            # Create new member
            if self.db_manager.create_member(member):
                MessageBox.show_info("Success", "Member added successfully!")
                self.show_members_screen()
            else:
                MessageBox.show_error("Error", "Failed to add member. NIM might already exist.")
    
    def show_profile_screen(self):
        """Show the user profile screen."""
        # Clear any existing main frames
        self.clear_main_frames()
        
        # Create main frame
        self.main_frame = ModernFrame(self.root)
        self.main_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        self.main_frame.grid_columnconfigure(0, weight=1)
        
        # Screen title
        title_label = ModernLabel(
            self.main_frame,
            text="User Profile",
            font_size=24
        )
        title_label.grid(row=0, column=0, pady=(10, 20))
        
        # Profile info frame
        info_frame = ModernFrame(self.main_frame, fg_color="transparent")
        info_frame.grid(row=1, column=0, sticky="ew", padx=20, pady=10)
        info_frame.grid_columnconfigure(1, weight=1)
        
        # Display user info
        user = self.auth_manager.get_current_user()
        if user:
            # Username
            username_label = ModernLabel(info_frame, text="Username:")
            username_label.grid(row=0, column=0, sticky="w", padx=(0, 10), pady=5)
            
            username_value = ModernLabel(info_frame, text=user.username)
            username_value.grid(row=0, column=1, sticky="w", pady=5)
            
            # Created at
            created_label = ModernLabel(info_frame, text="Account Created:")
            created_label.grid(row=1, column=0, sticky="w", padx=(0, 10), pady=5)
            
            from utils import format_date
            created_value = ModernLabel(info_frame, text=format_date(user.created_at))
            created_value.grid(row=1, column=1, sticky="w", pady=5)
        
        # Change password frame
        password_frame = ModernFrame(self.main_frame, fg_color="transparent")
        password_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=20)
        password_frame.grid_columnconfigure(1, weight=1)
        
        # Change password title
        password_title = ModernLabel(
            password_frame,
            text="Change Password",
            font_size=18
        )
        password_title.grid(row=0, column=0, columnspan=2, pady=(10, 15))
        
        # Old password
        old_pass_label = ModernLabel(password_frame, text="Current Password:")
        old_pass_label.grid(row=1, column=0, sticky="w", padx=(0, 10), pady=5)
        
        self.old_password_entry = ModernEntry(
            password_frame,
            placeholder_text="Enter current password",
            show="*"
        )
        self.old_password_entry.grid(row=1, column=1, sticky="ew", pady=5)
        
        # New password
        new_pass_label = ModernLabel(password_frame, text="New Password:")
        new_pass_label.grid(row=2, column=0, sticky="w", padx=(0, 10), pady=5)
        
        self.new_password_entry = ModernEntry(
            password_frame,
            placeholder_text="Enter new password",
            show="*"
        )
        self.new_password_entry.grid(row=2, column=1, sticky="ew", pady=5)
        
        # Confirm new password
        confirm_pass_label = ModernLabel(password_frame, text="Confirm New Password:")
        confirm_pass_label.grid(row=3, column=0, sticky="w", padx=(0, 10), pady=5)
        
        self.confirm_password_entry = ModernEntry(
            password_frame,
            placeholder_text="Confirm new password",
            show="*"
        )
        self.confirm_password_entry.grid(row=3, column=1, sticky="ew", pady=5)
        
        # Change password button
        change_pass_btn = ModernButton(
            password_frame,
            text="Change Password",
            command=self.change_password
        )
        change_pass_btn.grid(row=4, column=0, columnspan=2, pady=20)
    
    def change_password(self):
        """Handle password change."""
        old_pass = self.old_password_entry.get().strip()
        new_pass = self.new_password_entry.get().strip()
        confirm_pass = self.confirm_password_entry.get().strip()
        
        if not old_pass or not new_pass or not confirm_pass:
            MessageBox.show_error("Error", "Please fill in all password fields.")
            return
        
        if new_pass != confirm_pass:
            MessageBox.show_error("Error", "New passwords do not match.")
            return
        
        if len(new_pass) < 6:
            MessageBox.show_error("Error", "Password must be at least 6 characters long.")
            return
        
        if self.auth_manager.change_password(old_pass, new_pass):
            MessageBox.show_info("Success", "Password changed successfully!")
            
            # Clear password fields
            self.old_password_entry.delete(0, tk.END)
            self.new_password_entry.delete(0, tk.END)
            self.confirm_password_entry.delete(0, tk.END)
        else:
            MessageBox.show_error("Error", "Failed to change password. Check your current password.")
    
    def clear_main_frames(self):
        """Clear all main frames."""
        if self.main_frame:
            self.main_frame.destroy()
            self.main_frame = None
        
        if self.add_edit_frame:
            self.add_edit_frame.destroy()
            self.add_edit_frame = None
    
    def on_closing(self):
        """Handle application closing."""
        self.root.quit()


def main():
    """Main entry point of the application."""
    app = App()
    app.run()


if __name__ == "__main__":
    main()