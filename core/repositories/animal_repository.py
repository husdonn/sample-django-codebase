"""
Animal repository for data access operations.
"""
from typing import Optional, List
from django.db.models import QuerySet
from core.models import Animal
from .base_repository import BaseRepository


class AnimalRepository(BaseRepository):
    """
    Repository for Animal model.
    Implements BaseRepository abstract methods.
    """
    
    def __init__(self):
        """
        Initialize AnimalRepository with Animal model.
        """
        super().__init__(Animal)

    def get_model(self):
        """
        Implementation of abstract method from BaseRepository.
        
        Returns:
            Animal model class
        """
        return Animal

    def get_by_species(self, species: str) -> QuerySet:
        """
        Get all animals by species.
        
        Args:
            species: Species name
            
        Returns:
            QuerySet of animals
        """
        return self.model.objects.filter(species__icontains=species, is_active=True)

    def get_by_animal_type(self, animal_type: str) -> QuerySet:
        """
        Get all animals by type (mammal, bird, etc.).
        
        Args:
            animal_type: Type of animal
            
        Returns:
            QuerySet of animals
        """
        return self.model.objects.filter(animal_type=animal_type, is_active=True)

    def search_by_name(self, name: str) -> QuerySet:
        """
        Search animals by name (case-insensitive partial match).
        
        Args:
            name: Name to search for
            
        Returns:
            QuerySet of matching animals
        """
        return self.model.objects.filter(name__icontains=name, is_active=True)

    def get_by_breed(self, breed: str) -> QuerySet:
        """
        Get all animals by breed.
        
        Args:
            breed: Breed name
            
        Returns:
            QuerySet of animals
        """
        return self.model.objects.filter(breed__icontains=breed, is_active=True)

    def get_by_age_range(self, min_age: int, max_age: int) -> QuerySet:
        """
        Get animals within an age range.
        
        Args:
            min_age: Minimum age
            max_age: Maximum age
            
        Returns:
            QuerySet of animals
        """
        return self.model.objects.filter(
            age__gte=min_age,
            age__lte=max_age,
            is_active=True
        )

    def get_by_weight_range(self, min_weight: float, max_weight: float) -> QuerySet:
        """
        Get animals within a weight range.
        
        Args:
            min_weight: Minimum weight
            max_weight: Maximum weight
            
        Returns:
            QuerySet of animals
        """
        return self.model.objects.filter(
            weight__gte=min_weight,
            weight__lte=max_weight,
            is_active=True
        )

    def get_active_animals_count(self) -> int:
        """
        Get count of active animals.
        
        Returns:
            Count of active animals
        """
        return self.model.objects.filter(is_active=True).count()

    def bulk_create(self, animals_data: List[dict]) -> List[Animal]:
        """
        Bulk create multiple animals.
        
        Args:
            animals_data: List of animal data dictionaries
            
        Returns:
            List of created Animal instances
        """
        animals = [Animal(**data) for data in animals_data]
        return Animal.objects.bulk_create(animals)

    def get_statistics_by_type(self) -> dict:
        """
        Get statistics of animals grouped by type.
        
        Returns:
            Dictionary with animal type counts
        """
        from django.db.models import Count
        stats = self.model.objects.filter(is_active=True).values('animal_type').annotate(
            count=Count('id')
        )
        return {item['animal_type']: item['count'] for item in stats}

