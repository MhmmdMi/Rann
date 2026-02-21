"""
Reusable UI components for the Organization Member Management System.
"""

import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk
from typing import Callable, Optional, Any
from config import Config


class ModernButton(ctk.CTkButton):
    """A modern styled button component."""
    
    def __init__(self, master, text: str, command: Callable = None, 
                 button_color: str = "#1f6aa5", hover_color: str = "#144870",
                 corner_radius: int = 8, height: int = 36, font_size: int = 14, **kwargs):
        """
        Initialize the modern button.
        
        Args:
            master: Parent widget
            text: Button text
            command: Command to execute when clicked
            button_color: Primary color of the button
            hover_color: Color when mouse hovers over button
            corner_radius: Radius of button corners
            height: Height of the button
            font_size: Size of the font
            **kwargs: Additional arguments passed to CTkButton
        """
        super().__init__(
            master=master,
            text=text,
            command=command,
            fg_color=button_color,
            hover_color=hover_color,
            corner_radius=corner_radius,
            height=height,
            font=ctk.CTkFont(size=font_size),
            **kwargs
        )


class ModernEntry(ctk.CTkEntry):
    """A modern styled entry component."""
    
    def __init__(self, master, placeholder_text: str = "", 
                 height: int = 36, font_size: int = 14, **kwargs):
        """
        Initialize the modern entry.
        
        Args:
            master: Parent widget
            placeholder_text: Placeholder text to display
            height: Height of the entry
            font_size: Size of the font
            **kwargs: Additional arguments passed to CTkEntry
        """
        super().__init__(
            master=master,
            placeholder_text=placeholder_text,
            height=height,
            font=ctk.CTkFont(size=font_size),
            **kwargs
        )


class ModernLabel(ctk.CTkLabel):
    """A modern styled label component."""
    
    def __init__(self, master, text: str, font_size: int = 14, 
                 text_color: str = "default_theme", **kwargs):
        """
        Initialize the modern label.
        
        Args:
            master: Parent widget
            text: Label text
            font_size: Size of the font
            text_color: Color of the text
            **kwargs: Additional arguments passed to CTkLabel
        """
        super().__init__(
            master=master,
            text=text,
            font=ctk.CTkFont(size=font_size),
            text_color=text_color,
            **kwargs
        )


class ModernFrame(ctk.CTkFrame):
    """A modern styled frame component."""
    
    def __init__(self, master, corner_radius: int = 10, 
                 fg_color: str = "transparent", **kwargs):
        """
        Initialize the modern frame.
        
        Args:
            master: Parent widget
            corner_radius: Radius of frame corners
            fg_color: Foreground color of the frame
            **kwargs: Additional arguments passed to CTkFrame
        """
        super().__init__(
            master=master,
            corner_radius=corner_radius,
            fg_color=fg_color,
            **kwargs
        )


class ModernTextbox(ctk.CTkTextbox):
    """A modern styled textbox component."""
    
    def __init__(self, master, height: int = 100, width: int = 200,
                 font_size: int = 14, **kwargs):
        """
        Initialize the modern textbox.
        
        Args:
            master: Parent widget
            height: Height of the textbox
            width: Width of the textbox
            font_size: Size of the font
            **kwargs: Additional arguments passed to CTkTextbox
        """
        super().__init__(
            master=master,
            height=height,
            width=width,
            font=ctk.CTkFont(size=font_size),
            **kwargs
        )


class LoadingIndicator(ctk.CTkProgressBar):
    """A loading indicator component."""
    
    def __init__(self, master, mode: str = "indeterminate", 
                 height: int = 6, **kwargs):
        """
        Initialize the loading indicator.
        
        Args:
            master: Parent widget
            mode: Mode of the progress bar ('determinate' or 'indeterminate')
            height: Height of the progress bar
            **kwargs: Additional arguments passed to CTkProgressBar
        """
        super().__init__(
            master=master,
            mode=mode,
            height=height,
            **kwargs
        )
    
    def start_loading(self):
        """Start the loading animation."""
        self.start()
    
    def stop_loading(self):
        """Stop the loading animation."""
        self.stop()


class MessageBox:
    """A utility class for displaying various types of message boxes."""
    
    @staticmethod
    def show_info(title: str, message: str, parent: tk.Widget = None):
        """
        Show an information message box.
        
        Args:
            title: Title of the message box
            message: Message content
            parent: Parent widget (optional)
        """
        messagebox.showinfo(title, message, parent=parent)
    
    @staticmethod
    def show_warning(title: str, message: str, parent: tk.Widget = None):
        """
        Show a warning message box.
        
        Args:
            title: Title of the message box
            message: Message content
            parent: Parent widget (optional)
        """
        messagebox.showwarning(title, message, parent=parent)
    
    @staticmethod
    def show_error(title: str, message: str, parent: tk.Widget = None):
        """
        Show an error message box.
        
        Args:
            title: Title of the message box
            message: Message content
            parent: Parent widget (optional)
        """
        messagebox.showerror(title, message, parent=parent)
    
    @staticmethod
    def ask_yes_no(title: str, message: str, parent: tk.Widget = None) -> bool:
        """
        Show a yes/no question dialog.
        
        Args:
            title: Title of the dialog
            message: Question message
            parent: Parent widget (optional)
            
        Returns:
            True if user clicked 'Yes', False if 'No'
        """
        return messagebox.askyesno(title, message, parent=parent)


class ThemeSwitcher(ctk.CTkSwitch):
    """A theme switcher component."""
    
    def __init__(self, master, callback: Callable = None, **kwargs):
        """
        Initialize the theme switcher.
        
        Args:
            master: Parent widget
            callback: Function to call when theme changes
            **kwargs: Additional arguments passed to CTkSwitch
        """
        self.callback = callback
        super().__init__(
            master=master,
            text="Dark Mode",
            command=self._switch_theme,
            **kwargs
        )
        
        # Set initial state based on config
        if Config.DEFAULT_THEME == "dark":
            self.select()
        else:
            self.deselect()
    
    def _switch_theme(self):
        """Handle theme switching."""
        if self.get():
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")
        
        if self.callback:
            self.callback()


class AnimatedFrame(ctk.CTkFrame):
    """An animated frame component with fade-in/out effects."""
    
    def __init__(self, master, **kwargs):
        """
        Initialize the animated frame.
        
        Args:
            master: Parent widget
            **kwargs: Additional arguments passed to CTkFrame
        """
        super().__init__(master=master, **kwargs)
        self.alpha = 1.0  # Opacity level (0.0 to 1.0)
    
    def fade_in(self, duration: int = None):
        """
        Fade in the frame.
        
        Args:
            duration: Duration of fade in milliseconds
        """
        duration = duration or Config.FADE_IN_DURATION
        self._fade_step(0.0, 1.0, duration)
    
    def fade_out(self, duration: int = None, destroy_after: bool = False):
        """
        Fade out the frame.
        
        Args:
            duration: Duration of fade out milliseconds
            destroy_after: Whether to destroy the frame after fading out
        """
        duration = duration or Config.FADE_OUT_DURATION
        self._fade_step(1.0, 0.0, duration, destroy_after)
    
    def _fade_step(self, start_alpha: float, end_alpha: float, 
                   duration: int, destroy_after: bool = False):
        """
        Internal method to handle the fade animation.
        
        Args:
            start_alpha: Starting alpha value
            end_alpha: Ending alpha value
            duration: Duration of animation in milliseconds
            destroy_after: Whether to destroy the frame after animation
        """
        steps = 10
        step_duration = duration // steps
        alpha_diff = end_alpha - start_alpha
        
        def update_alpha(step=0):
            if step <= steps:
                new_alpha = start_alpha + (alpha_diff * step / steps)
                # In CustomTkinter, we can't directly set alpha, so we'll just continue
                # This is a placeholder for actual alpha implementation
                self.after(step_duration, lambda: update_alpha(step + 1))
            elif destroy_after:
                self.destroy()
        
        update_alpha()


class SearchBox(ctk.CTkEntry):
    """A search box component with search icon."""
    
    def __init__(self, master, placeholder_text: str = "Search...", 
                 on_search: Callable = None, **kwargs):
        """
        Initialize the search box.
        
        Args:
            master: Parent widget
            placeholder_text: Placeholder text for the search box
            on_search: Callback function when search is performed
            **kwargs: Additional arguments passed to CTkEntry
        """
        super().__init__(
            master=master,
            placeholder_text=placeholder_text,
            **kwargs
        )
        
        self.on_search = on_search
        self.bind('<Return>', self._handle_search)
        
        # Add search button next to the entry
        self.search_button = ctk.CTkButton(
            master=master,
            text="🔍",
            width=36,
            command=self._handle_search
        )
    
    def _handle_search(self, event=None):
        """Handle the search action."""
        if self.on_search:
            query = self.get()
            self.on_search(query)


class DataTable(ctk.CTkScrollableFrame):
    """A scrollable data table component."""
    
    def __init__(self, master, headers: list, data: list = None, 
                 on_select: Callable = None, **kwargs):
        """
        Initialize the data table.
        
        Args:
            master: Parent widget
            headers: List of column headers
            data: Initial data to display
            on_select: Callback when a row is selected
            **kwargs: Additional arguments passed to CTkScrollableFrame
        """
        super().__init__(master=master, **kwargs)
        
        self.headers = headers
        self.data = data or []
        self.on_select = on_select
        self.rows = []
        
        self._render_headers()
        self._render_data()
    
    def _render_headers(self):
        """Render the header row."""
        for col, header in enumerate(self.headers):
            header_label = ctk.CTkLabel(
                self,
                text=header,
                font=ctk.CTkFont(weight="bold"),
                anchor="w"
            )
            header_label.grid(row=0, column=col, padx=5, pady=(0, 5), sticky="ew")
    
    def _render_data(self):
        """Render the data rows."""
        for i, row_data in enumerate(self.data):
            row_frame = ctk.CTkFrame(self)
            row_frame.grid(row=i+1, column=0, columnspan=len(self.headers), 
                          padx=2, pady=2, sticky="ew", padx=(0, 10))
            
            for j, cell_data in enumerate(row_data):
                cell_label = ctk.CTkLabel(
                    row_frame,
                    text=str(cell_data),
                    anchor="w"
                )
                cell_label.grid(row=0, column=j, padx=5, pady=5, sticky="ew")
            
            # Make entire row clickable
            row_frame.bind("<Button-1>", lambda e, r=i: self._on_row_click(r))
            for child in row_frame.winfo_children():
                child.bind("<Button-1>", lambda e, r=i: self._on_row_click(r))
            
            self.rows.append(row_frame)
    
    def _on_row_click(self, row_index: int):
        """Handle row click event."""
        if self.on_select:
            self.on_select(row_index, self.data[row_index])
    
    def update_data(self, new_data: list):
        """
        Update the table with new data.
        
        Args:
            new_data: New data to display
        """
        self.data = new_data
        
        # Clear existing rows
        for row in self.rows:
            row.destroy()
        self.rows = []
        
        # Re-render data
        self._render_data()