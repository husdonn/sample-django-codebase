"""
Formatting utilities with static methods.
"""
from typing import Any, Dict
from datetime import datetime


class Formatter:
    """
    Utility class with static methods for formatting data.
    """
    
    @staticmethod
    def format_response(success: bool, data: Any = None, message: str = "", errors: list = None) -> Dict:
        """
        Format a standard API response.
        
        Args:
            success: Whether operation was successful
            data: Response data
            message: Response message
            errors: List of errors if any
            
        Returns:
            Formatted response dictionary
        """
        response = {
            'success': success,
            'message': message,
        }
        
        if data is not None:
            response['data'] = data
        
        if errors:
            response['errors'] = errors
        
        return response

    @staticmethod
    def format_date(date_obj: datetime, format_str: str = "%Y-%m-%d") -> str:
        """
        Format a date object to string.
        
        Args:
            date_obj: Date object to format
            format_str: Format string
            
        Returns:
            Formatted date string
        """
        if date_obj is None:
            return None
        return date_obj.strftime(format_str)

    @staticmethod
    def format_datetime(datetime_obj: datetime, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
        """
        Format a datetime object to string.
        
        Args:
            datetime_obj: Datetime object to format
            format_str: Format string
            
        Returns:
            Formatted datetime string
        """
        if datetime_obj is None:
            return None
        return datetime_obj.strftime(format_str)

    @staticmethod
    def format_name(name: str) -> str:
        """
        Format a name (title case).
        
        Args:
            name: Name to format
            
        Returns:
            Formatted name
        """
        if not name:
            return ""
        return name.strip().title()

    @staticmethod
    def format_phone(phone: str) -> str:
        """
        Format a phone number.
        
        Args:
            phone: Phone number to format
            
        Returns:
            Formatted phone number
        """
        if not phone:
            return ""
        # Remove all non-numeric characters
        digits = ''.join(filter(str.isdigit, phone))
        return digits

    @staticmethod
    def sanitize_string(text: str) -> str:
        """
        Sanitize a string by removing extra whitespace.
        
        Args:
            text: Text to sanitize
            
        Returns:
            Sanitized text
        """
        if not text:
            return ""
        return ' '.join(text.split())

