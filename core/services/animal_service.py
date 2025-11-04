"""
Animal service for business logic.
"""
from typing import List, Optional, Dict, Any
from django.db.models import QuerySet
from core.models import Animal
from core.repositories import AnimalRepository
from core.utils import Validator, Formatter
from core.constants import MSG_CREATED, MSG_UPDATED, MSG_DELETED, MSG_NOT_FOUND, MSG_VALIDATION_ERROR


class AnimalService:
    """
    Service class for Animal-related business logic.
    Demonstrates function composition and business logic separation.
    """
    
    def __init__(self):
        """
        Initialize AnimalService with AnimalRepository.
        """
        self.repository = AnimalRepository()

    def get_all_animals(self) -> QuerySet:
        """
        Get all animals.
        
        Returns:
            QuerySet of all animals
        """
        return self.repository.get_all()

    def get_active_animals(self) -> QuerySet:
        """
        Get all active animals.
        
        Returns:
            QuerySet of active animals
        """
        return self.repository.get_active()

    def get_animal_by_id(self, animal_id: int) -> Optional[Animal]:
        """
        Get animal by ID.
        
        Args:
            animal_id: Animal ID
            
        Returns:
            Animal instance or None
        """
        return self.repository.get_by_id(animal_id)

    def create_animal(self, data: Dict[str, Any]) -> Dict:
        """
        Create a new animal with validation.
        
        Args:
            data: Animal data dictionary
            
        Returns:
            Response dictionary with success status and data/errors
        """
        # Validate data
        is_valid, errors = Validator.validate_animal_data(data)
        if not is_valid:
            return Formatter.format_response(False, None, MSG_VALIDATION_ERROR, errors)

        # Format data
        if 'name' in data:
            data['name'] = Formatter.format_name(data['name'])

        # Create animal
        try:
            animal = self.repository.create(data)
            return Formatter.format_response(
                True,
                self._serialize_animal(animal),
                MSG_CREATED
            )
        except Exception as e:
            return Formatter.format_response(False, None, str(e), [str(e)])

    def update_animal(self, animal_id: int, data: Dict[str, Any]) -> Dict:
        """
        Update an existing animal with validation.
        
        Args:
            animal_id: Animal ID
            data: Updated animal data
            
        Returns:
            Response dictionary with success status and data/errors
        """
        # Check if animal exists
        animal = self.repository.get_by_id(animal_id)
        if not animal:
            return Formatter.format_response(False, None, MSG_NOT_FOUND)

        # Validate data (partial validation for update)
        errors = []
        if 'name' in data:
            is_valid, error = Validator.validate_name(data['name'])
            if not is_valid:
                errors.append(error)
        if 'age' in data and data['age'] is not None:
            is_valid, error = Validator.validate_age(data['age'])
            if not is_valid:
                errors.append(error)
        if 'weight' in data and data['weight'] is not None:
            if data['weight'] <= 0:
                errors.append("Weight must be positive")

        if errors:
            return Formatter.format_response(False, None, MSG_VALIDATION_ERROR, errors)

        # Format data
        if 'name' in data:
            data['name'] = Formatter.format_name(data['name'])

        # Update animal
        try:
            updated_animal = self.repository.update(animal_id, data)
            return Formatter.format_response(
                True,
                self._serialize_animal(updated_animal),
                MSG_UPDATED
            )
        except Exception as e:
            return Formatter.format_response(False, None, str(e), [str(e)])

    def delete_animal(self, animal_id: int, soft: bool = True) -> Dict:
        """
        Delete an animal (soft or hard delete).
        
        Args:
            animal_id: Animal ID
            soft: If True, perform soft delete; otherwise hard delete
            
        Returns:
            Response dictionary with success status
        """
        animal = self.repository.get_by_id(animal_id)
        if not animal:
            return Formatter.format_response(False, None, MSG_NOT_FOUND)

        try:
            if soft:
                self.repository.soft_delete(animal_id)
            else:
                self.repository.delete(animal_id)
            
            return Formatter.format_response(True, None, MSG_DELETED)
        except Exception as e:
            return Formatter.format_response(False, None, str(e), [str(e)])

    def search_animals_by_name(self, name: str) -> List[Dict]:
        """
        Search animals by name.
        
        Args:
            name: Name to search for
            
        Returns:
            List of serialized animals
        """
        animals = self.repository.search_by_name(name)
        return [self._serialize_animal(animal) for animal in animals]

    def get_animals_by_species(self, species: str) -> List[Dict]:
        """
        Get animals by species.
        
        Args:
            species: Species to filter by
            
        Returns:
            List of serialized animals
        """
        animals = self.repository.get_by_species(species)
        return [self._serialize_animal(animal) for animal in animals]

    def get_animals_by_type(self, animal_type: str) -> List[Dict]:
        """
        Get animals by type.
        
        Args:
            animal_type: Animal type to filter by
            
        Returns:
            List of serialized animals
        """
        animals = self.repository.get_by_animal_type(animal_type)
        return [self._serialize_animal(animal) for animal in animals]

    def get_statistics(self) -> Dict:
        """
        Get statistics about animals.
        
        Returns:
            Dictionary with statistics
        """
        return {
            'total_animals': self.repository.count(),
            'active_animals': self.repository.get_active_animals_count(),
            'inactive_animals': self.repository.count(is_active=False),
            'by_type': self.repository.get_statistics_by_type()
        }

    def _serialize_animal(self, animal: Animal) -> Dict:
        """
        Serialize animal instance to dictionary.
        
        Args:
            animal: Animal instance
            
        Returns:
            Serialized animal data
        """
        return {
            'id': animal.id,
            'name': animal.name,
            'species': animal.species,
            'breed': animal.breed,
            'age': animal.age,
            'gender': animal.gender,
            'color': animal.color,
            'weight': float(animal.weight) if animal.weight else None,
            'animal_type': animal.animal_type,
            'description': animal.description,
            'is_active': animal.is_active,
            'created_at': animal.created_at.isoformat(),
            'updated_at': animal.updated_at.isoformat(),
        }

