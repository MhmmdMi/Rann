"""
Utility functions for the Organization Member Management System.
"""

import re
from datetime import datetime
from typing import Any, Dict, List, Optional


def validate_email(email: str) -> bool:
    """
    Validate email format using regex.
    
    Args:
        email: Email address to validate
        
    Returns:
        True if email format is valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def validate_nim(nim: str) -> bool:
    """
    Validate NIM format (alphanumeric, 6-20 characters).
    
    Args:
        nim: NIM to validate
        
    Returns:
        True if NIM format is valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9]{6,20}$'
    return re.match(pattern, nim) is not None


def validate_phone(phone: str) -> bool:
    """
    Validate phone number format (allows digits, spaces, hyphens, parentheses, plus signs).
    
    Args:
        phone: Phone number to validate
        
    Returns:
        True if phone format is valid, False otherwise
    """
    pattern = r'^[\d\s\-\+\(\)]{7,15}$'
    return re.match(pattern, phone) is not None


def format_date(date_obj: Optional[datetime]) -> str:
    """
    Format a datetime object to a readable string.
    
    Args:
        date_obj: Datetime object to format
        
    Returns:
        Formatted date string or empty string if date_obj is None
    """
    if date_obj is None:
        return ""
    if isinstance(date_obj, str):
        try:
            date_obj = datetime.fromisoformat(date_obj.replace('Z', '+00:00'))
        except ValueError:
            return date_obj
    return date_obj.strftime("%Y-%m-%d %H:%M:%S")


def sanitize_input(text: str) -> str:
    """
    Sanitize user input by removing potentially harmful characters.
    
    Args:
        text: Input text to sanitize
        
    Returns:
        Sanitized text
    """
    if text is None:
        return ""
    # Remove HTML tags and potentially harmful characters
    sanitized = re.sub(r'<[^>]*>', '', text)
    return sanitized.strip()


def truncate_text(text: str, max_length: int = 50) -> str:
    """
    Truncate text to a specified length with ellipsis if needed.
    
    Args:
        text: Text to truncate
        max_length: Maximum length of the text
        
    Returns:
        Truncated text with ellipsis if necessary
    """
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."


def format_table_row(data: List[str], widths: List[int]) -> str:
    """
    Format a table row with proper column alignment.
    
    Args:
        data: List of column values
        widths: List of column widths
        
    Returns:
        Formatted table row string
    """
    formatted_cols = []
    for item, width in zip(data, widths):
        formatted_cols.append(f"{item:<{width}}")
    return "| " + " | ".join(formatted_cols) + " |"


def calculate_age(birth_date: datetime) -> int:
    """
    Calculate age based on birth date.
    
    Args:
        birth_date: Birth date
        
    Returns:
        Age in years
    """
    today = datetime.today()
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))


def format_currency(amount: float, currency: str = "Rp") -> str:
    """
    Format monetary amounts with currency symbol.
    
    Args:
        amount: Amount to format
        currency: Currency symbol to use
        
    Returns:
        Formatted currency string
    """
    return f"{currency} {amount:,.2f}"


def is_valid_date_string(date_string: str) -> bool:
    """
    Check if a string represents a valid date in YYYY-MM-DD format.
    
    Args:
        date_string: Date string to validate
        
    Returns:
        True if date string is valid, False otherwise
    """
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def safe_int_convert(value: Any, default: int = 0) -> int:
    """
    Safely convert a value to integer.
    
    Args:
        value: Value to convert
        default: Default value if conversion fails
        
    Returns:
        Converted integer or default value
    """
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


def safe_float_convert(value: Any, default: float = 0.0) -> float:
    """
    Safely convert a value to float.
    
    Args:
        value: Value to convert
        default: Default value if conversion fails
        
    Returns:
        Converted float or default value
    """
    try:
        return float(value)
    except (ValueError, TypeError):
        return default