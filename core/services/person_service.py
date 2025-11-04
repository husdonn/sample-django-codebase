"""
Person service for business logic.
"""
from typing import List, Optional, Dict, Any
from django.db.models import QuerySet
from core.models import Person
from core.repositories import PersonRepository
from core.utils import Validator, Formatter
from core.constants import MSG_CREATED, MSG_UPDATED, MSG_DELETED, MSG_NOT_FOUND, MSG_VALIDATION_ERROR


class PersonService:
    """
    Service class for Person-related business logic.
    Demonstrates function composition and business logic separation.
    """
    
    def __init__(self):
        """
        Initialize PersonService with PersonRepository.
        """
        self.repository = PersonRepository()

    def get_all_persons(self) -> QuerySet:
        """
        Get all persons.
        
        Returns:
            QuerySet of all persons
        """
        return self.repository.get_all()

    def get_active_persons(self) -> QuerySet:
        """
        Get all active persons.
        
        Returns:
            QuerySet of active persons
        """
        return self.repository.get_active()

    def get_person_by_id(self, person_id: int) -> Optional[Person]:
        """
        Get person by ID.
        
        Args:
            person_id: Person ID
            
        Returns:
            Person instance or None
        """
        return self.repository.get_by_id(person_id)

    def get_person_by_email(self, email: str) -> Optional[Person]:
        """
        Get person by email.
        
        Args:
            email: Email address
            
        Returns:
            Person instance or None
        """
        return self.repository.get_by_email(email)

    def create_person(self, data: Dict[str, Any]) -> Dict:
        """
        Create a new person with validation.
        
        Args:
            data: Person data dictionary
            
        Returns:
            Response dictionary with success status and data/errors
        """
        # Validate data
        is_valid, errors = Validator.validate_person_data(data)
        if not is_valid:
            return Formatter.format_response(False, None, MSG_VALIDATION_ERROR, errors)

        # Check if email already exists
        if self.repository.email_exists(data['email']):
            return Formatter.format_response(
                False, None, MSG_VALIDATION_ERROR, ['Email already exists']
            )

        # Format data
        if 'name' in data:
            data['name'] = Formatter.format_name(data['name'])
        if 'phone' in data and data['phone']:
            data['phone'] = Formatter.format_phone(data['phone'])

        # Create person
        try:
            person = self.repository.create(data)
            return Formatter.format_response(
                True,
                self._serialize_person(person),
                MSG_CREATED
            )
        except Exception as e:
            return Formatter.format_response(False, None, str(e), [str(e)])

    def update_person(self, person_id: int, data: Dict[str, Any]) -> Dict:
        """
        Update an existing person with validation.
        
        Args:
            person_id: Person ID
            data: Updated person data
            
        Returns:
            Response dictionary with success status and data/errors
        """
        # Check if person exists
        person = self.repository.get_by_id(person_id)
        if not person:
            return Formatter.format_response(False, None, MSG_NOT_FOUND)

        # Validate data (partial validation for update)
        errors = []
        if 'name' in data:
            is_valid, error = Validator.validate_name(data['name'])
            if not is_valid:
                errors.append(error)
        if 'email' in data:
            if not Validator.validate_email(data['email']):
                errors.append("Invalid email format")
            # Check email uniqueness
            if self.repository.email_exists(data['email'], exclude_id=person_id):
                errors.append("Email already exists")
        if 'age' in data and data['age'] is not None:
            is_valid, error = Validator.validate_age(data['age'])
            if not is_valid:
                errors.append(error)

        if errors:
            return Formatter.format_response(False, None, MSG_VALIDATION_ERROR, errors)

        # Format data
        if 'name' in data:
            data['name'] = Formatter.format_name(data['name'])
        if 'phone' in data and data['phone']:
            data['phone'] = Formatter.format_phone(data['phone'])

        # Update person
        try:
            updated_person = self.repository.update(person_id, data)
            return Formatter.format_response(
                True,
                self._serialize_person(updated_person),
                MSG_UPDATED
            )
        except Exception as e:
            return Formatter.format_response(False, None, str(e), [str(e)])

    def delete_person(self, person_id: int, soft: bool = True) -> Dict:
        """
        Delete a person (soft or hard delete).
        
        Args:
            person_id: Person ID
            soft: If True, perform soft delete; otherwise hard delete
            
        Returns:
            Response dictionary with success status
        """
        person = self.repository.get_by_id(person_id)
        if not person:
            return Formatter.format_response(False, None, MSG_NOT_FOUND)

        try:
            if soft:
                self.repository.soft_delete(person_id)
            else:
                self.repository.delete(person_id)
            
            return Formatter.format_response(True, None, MSG_DELETED)
        except Exception as e:
            return Formatter.format_response(False, None, str(e), [str(e)])

    def search_persons_by_name(self, name: str) -> List[Dict]:
        """
        Search persons by name.
        
        Args:
            name: Name to search for
            
        Returns:
            List of serialized persons
        """
        persons = self.repository.search_by_name(name)
        return [self._serialize_person(person) for person in persons]

    def get_persons_by_nationality(self, nationality: str) -> List[Dict]:
        """
        Get persons by nationality.
        
        Args:
            nationality: Nationality to filter by
            
        Returns:
            List of serialized persons
        """
        persons = self.repository.get_by_nationality(nationality)
        return [self._serialize_person(person) for person in persons]

    def get_statistics(self) -> Dict:
        """
        Get statistics about persons.
        
        Returns:
            Dictionary with statistics
        """
        return {
            'total_persons': self.repository.count(),
            'active_persons': self.repository.get_active_persons_count(),
            'inactive_persons': self.repository.count(is_active=False)
        }

    def _serialize_person(self, person: Person) -> Dict:
        """
        Serialize person instance to dictionary.
        
        Args:
            person: Person instance
            
        Returns:
            Serialized person data
        """
        return {
            'id': person.id,
            'name': person.name,
            'email': person.email,
            'phone': person.phone,
            'age': person.age,
            'gender': person.gender,
            'address': person.address,
            'date_of_birth': str(person.date_of_birth) if person.date_of_birth else None,
            'nationality': person.nationality,
            'is_active': person.is_active,
            'created_at': person.created_at.isoformat(),
            'updated_at': person.updated_at.isoformat(),
        }

