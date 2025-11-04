"""
Helper utilities with static methods.
"""
from datetime import datetime, timedelta
from typing import Optional


class DateHelper:
    """
    Utility class for date operations with static methods.
    """
    
    @staticmethod
    def get_current_date() -> datetime:
        """
        Get current date.
        
        Returns:
            Current datetime
        """
        return datetime.now()

    @staticmethod
    def calculate_age_from_birthdate(birthdate: datetime) -> Optional[int]:
        """
        Calculate age from birthdate.
        
        Args:
            birthdate: Date of birth
            
        Returns:
            Age in years or None
        """
        if birthdate is None:
            return None
        
        today = datetime.now().date()
        if hasattr(birthdate, 'date'):
            birthdate = birthdate.date()
        
        age = today.year - birthdate.year
        if (today.month, today.day) < (birthdate.month, birthdate.day):
            age -= 1
        
        return age

    @staticmethod
    def add_days(date: datetime, days: int) -> datetime:
        """
        Add days to a date.
        
        Args:
            date: Base date
            days: Number of days to add
            
        Returns:
            New date
        """
        return date + timedelta(days=days)

    @staticmethod
    def subtract_days(date: datetime, days: int) -> datetime:
        """
        Subtract days from a date.
        
        Args:
            date: Base date
            days: Number of days to subtract
            
        Returns:
            New date
        """
        return date - timedelta(days=days)

    @staticmethod
    def is_future_date(date: datetime) -> bool:
        """
        Check if date is in the future.
        
        Args:
            date: Date to check
            
        Returns:
            True if future date, False otherwise
        """
        return date > datetime.now()

    @staticmethod
    def is_past_date(date: datetime) -> bool:
        """
        Check if date is in the past.
        
        Args:
            date: Date to check
            
        Returns:
            True if past date, False otherwise
        """
        return date < datetime.now()


class StringHelper:
    """
    Utility class for string operations with static methods.
    """
    
    @staticmethod
    def to_uppercase(text: str) -> str:
        """
        Convert text to uppercase.
        
        Args:
            text: Text to convert
            
        Returns:
            Uppercase text
        """
        return text.upper() if text else ""

    @staticmethod
    def to_lowercase(text: str) -> str:
        """
        Convert text to lowercase.
        
        Args:
            text: Text to convert
            
        Returns:
            Lowercase text
        """
        return text.lower() if text else ""

    @staticmethod
    def truncate(text: str, length: int, suffix: str = "...") -> str:
        """
        Truncate text to specified length.
        
        Args:
            text: Text to truncate
            length: Maximum length
            suffix: Suffix to add if truncated
            
        Returns:
            Truncated text
        """
        if not text or len(text) <= length:
            return text
        return text[:length - len(suffix)] + suffix

    @staticmethod
    def slugify(text: str) -> str:
        """
        Convert text to slug format.
        
        Args:
            text: Text to slugify
            
        Returns:
            Slugified text
        """
        import re
        text = text.lower()
        text = re.sub(r'[^\w\s-]', '', text)
        text = re.sub(r'[-\s]+', '-', text)
        return text.strip('-')

    @staticmethod
    def capitalize_words(text: str) -> str:
        """
        Capitalize first letter of each word.
        
        Args:
            text: Text to capitalize
            
        Returns:
            Capitalized text
        """
        return text.title() if text else ""

    @staticmethod
    def remove_special_characters(text: str) -> str:
        """
        Remove special characters from text.
        
        Args:
            text: Text to clean
            
        Returns:
            Cleaned text
        """
        import re
        return re.sub(r'[^a-zA-Z0-9\s]', '', text) if text else ""

