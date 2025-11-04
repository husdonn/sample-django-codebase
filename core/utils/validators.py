"""
Validation utilities with static methods.
"""
import re
from typing import Dict, Any
from core.constants import MIN_NAME_LENGTH, MAX_NAME_LENGTH, MIN_AGE, MAX_AGE


class Validator:
    """
    Utility class with static methods for validation.
    """
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """
        Validate email format.
        
        Args:
            email: Email address to validate
            
        Returns:
            True if valid, False otherwise
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))

    @staticmethod
    def validate_name(name: str) -> tuple[bool, str]:
        """
        Validate name field.
        
        Args:
            name: Name to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not name or not name.strip():
            return False, "Name cannot be empty"
        
        if len(name) < MIN_NAME_LENGTH:
            return False, f"Name must be at least {MIN_NAME_LENGTH} characters"
        
        if len(name) > MAX_NAME_LENGTH:
            return False, f"Name cannot exceed {MAX_NAME_LENGTH} characters"
        
        return True, ""

    @staticmethod
    def validate_age(age: int) -> tuple[bool, str]:
        """
        Validate age value.
        
        Args:
            age: Age to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if age < MIN_AGE:
            return False, f"Age cannot be less than {MIN_AGE}"
        
        if age > MAX_AGE:
            return False, f"Age cannot exceed {MAX_AGE}"
        
        return True, ""

    @staticmethod
    def validate_phone(phone: str) -> bool:
        """
        Validate phone number format.
        
        Args:
            phone: Phone number to validate
            
        Returns:
            True if valid, False otherwise
        """
        if not phone:
            return True  # Phone is optional
        
        pattern = r'^\+?1?\d{9,15}$'
        return bool(re.match(pattern, phone.replace('-', '').replace(' ', '')))

    @staticmethod
    def validate_person_data(data: Dict[str, Any]) -> tuple[bool, list]:
        """
        Validate complete person data.
        
        Args:
            data: Dictionary of person data
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        # Validate name
        if 'name' in data:
            is_valid, error = Validator.validate_name(data['name'])
            if not is_valid:
                errors.append(error)
        else:
            errors.append("Name is required")
        
        # Validate email
        if 'email' in data:
            if not Validator.validate_email(data['email']):
                errors.append("Invalid email format")
        else:
            errors.append("Email is required")
        
        # Validate age if provided
        if 'age' in data and data['age'] is not None:
            is_valid, error = Validator.validate_age(data['age'])
            if not is_valid:
                errors.append(error)
        
        # Validate phone if provided
        if 'phone' in data and data['phone']:
            if not Validator.validate_phone(data['phone']):
                errors.append("Invalid phone format")
        
        return len(errors) == 0, errors

    @staticmethod
    def validate_animal_data(data: Dict[str, Any]) -> tuple[bool, list]:
        """
        Validate complete animal data.
        
        Args:
            data: Dictionary of animal data
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        # Validate name
        if 'name' in data:
            is_valid, error = Validator.validate_name(data['name'])
            if not is_valid:
                errors.append(error)
        else:
            errors.append("Name is required")
        
        # Validate species
        if 'species' not in data or not data['species']:
            errors.append("Species is required")
        
        # Validate age if provided
        if 'age' in data and data['age'] is not None:
            is_valid, error = Validator.validate_age(data['age'])
            if not is_valid:
                errors.append(error)
        
        # Validate weight if provided
        if 'weight' in data and data['weight'] is not None:
            if data['weight'] <= 0:
                errors.append("Weight must be positive")
        
        return len(errors) == 0, errors

