"""
Person repository for data access operations.
"""
from typing import Optional, List
from django.db.models import QuerySet
from core.models import Person
from .base_repository import BaseRepository


class PersonRepository(BaseRepository):
    """
    Repository for Person model.
    Implements BaseRepository abstract methods.
    """
    
    def __init__(self):
        """
        Initialize PersonRepository with Person model.
        """
        super().__init__(Person)

    def get_model(self):
        """
        Implementation of abstract method from BaseRepository.
        
        Returns:
            Person model class
        """
        return Person

    def get_by_email(self, email: str) -> Optional[Person]:
        """
        Get person by email address.
        
        Args:
            email: Email address
            
        Returns:
            Person instance or None
        """
        try:
            return self.model.objects.get(email=email)
        except self.model.DoesNotExist:
            return None

    def search_by_name(self, name: str) -> QuerySet:
        """
        Search persons by name (case-insensitive partial match).
        
        Args:
            name: Name to search for
            
        Returns:
            QuerySet of matching persons
        """
        return self.model.objects.filter(name__icontains=name, is_active=True)

    def get_by_nationality(self, nationality: str) -> QuerySet:
        """
        Get all persons by nationality.
        
        Args:
            nationality: Nationality to filter by
            
        Returns:
            QuerySet of persons
        """
        return self.model.objects.filter(nationality=nationality, is_active=True)

    def get_by_age_range(self, min_age: int, max_age: int) -> QuerySet:
        """
        Get persons within an age range.
        
        Args:
            min_age: Minimum age
            max_age: Maximum age
            
        Returns:
            QuerySet of persons
        """
        return self.model.objects.filter(
            age__gte=min_age,
            age__lte=max_age,
            is_active=True
        )

    def email_exists(self, email: str, exclude_id: Optional[int] = None) -> bool:
        """
        Check if email already exists (useful for validation).
        
        Args:
            email: Email to check
            exclude_id: Optional ID to exclude from check
            
        Returns:
            True if exists, False otherwise
        """
        queryset = self.model.objects.filter(email=email)
        if exclude_id:
            queryset = queryset.exclude(id=exclude_id)
        return queryset.exists()

    def get_active_persons_count(self) -> int:
        """
        Get count of active persons.
        
        Returns:
            Count of active persons
        """
        return self.model.objects.filter(is_active=True).count()

    def bulk_create(self, persons_data: List[dict]) -> List[Person]:
        """
        Bulk create multiple persons.
        
        Args:
            persons_data: List of person data dictionaries
            
        Returns:
            List of created Person instances
        """
        persons = [Person(**data) for data in persons_data]
        return Person.objects.bulk_create(persons)

