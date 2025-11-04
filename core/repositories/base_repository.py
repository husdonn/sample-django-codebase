"""
Base repository with common CRUD operations.
Demonstrates abstract class and abstract methods.
"""
from typing import List, Optional, Dict, Any
from django.db.models import Model, QuerySet


class BaseRepository:
    """
    Abstract base repository class.
    All repositories must inherit from this class and implement abstract methods.
    """
    
    def __init__(self, model: Model):
        """
        Initialize repository with a model.
        
        Args:
            model: Django model class
        """
        self.model = model

    def get_model(self) -> Model:
        """
        Abstract method to get the model class.
        Must be implemented by child classes.
        """
        raise NotImplementedError("Subclasses must implement get_model()")

    def get_all(self) -> QuerySet:
        """
        Get all records from the database.
        
        Returns:
            QuerySet of all records
        """
        return self.model.objects.all()

    def get_active(self) -> QuerySet:
        """
        Get all active records.
        
        Returns:
            QuerySet of active records
        """
        return self.model.objects.filter(is_active=True)

    def get_by_id(self, id: int) -> Optional[Model]:
        """
        Get a record by its ID.
        
        Args:
            id: Record ID
            
        Returns:
            Model instance or None
        """
        try:
            return self.model.objects.get(id=id)
        except self.model.DoesNotExist:
            return None

    def create(self, data: Dict[str, Any]) -> Model:
        """
        Create a new record.
        
        Args:
            data: Dictionary of field values
            
        Returns:
            Created model instance
        """
        instance = self.model(**data)
        instance.save()
        return instance

    def update(self, id: int, data: Dict[str, Any]) -> Optional[Model]:
        """
        Update an existing record.
        
        Args:
            id: Record ID
            data: Dictionary of field values to update
            
        Returns:
            Updated model instance or None
        """
        instance = self.get_by_id(id)
        if instance:
            for key, value in data.items():
                setattr(instance, key, value)
            instance.save()
            return instance
        return None

    def delete(self, id: int) -> bool:
        """
        Hard delete a record.
        
        Args:
            id: Record ID
            
        Returns:
            True if deleted, False otherwise
        """
        instance = self.get_by_id(id)
        if instance:
            instance.delete()
            return True
        return False

    def soft_delete(self, id: int) -> bool:
        """
        Soft delete a record by setting is_active to False.
        
        Args:
            id: Record ID
            
        Returns:
            True if deleted, False otherwise
        """
        instance = self.get_by_id(id)
        if instance:
            instance.soft_delete()
            return True
        return False

    def restore(self, id: int) -> bool:
        """
        Restore a soft-deleted record.
        
        Args:
            id: Record ID
            
        Returns:
            True if restored, False otherwise
        """
        instance = self.get_by_id(id)
        if instance:
            instance.restore()
            return True
        return False

    def filter(self, **kwargs) -> QuerySet:
        """
        Filter records by given criteria.
        
        Args:
            **kwargs: Filter criteria
            
        Returns:
            QuerySet of filtered records
        """
        return self.model.objects.filter(**kwargs)

    def exists(self, **kwargs) -> bool:
        """
        Check if a record exists with given criteria.
        
        Args:
            **kwargs: Filter criteria
            
        Returns:
            True if exists, False otherwise
        """
        return self.model.objects.filter(**kwargs).exists()

    def count(self, **kwargs) -> int:
        """
        Count records matching given criteria.
        
        Args:
            **kwargs: Filter criteria
            
        Returns:
            Count of matching records
        """
        if kwargs:
            return self.model.objects.filter(**kwargs).count()
        return self.model.objects.count()

