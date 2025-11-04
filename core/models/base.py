"""
Abstract base classes demonstrating abstract methods and inheritance.
"""
from django.db import models
from django.utils import timezone


class BaseEntity(models.Model):
    """
    Abstract base class for all entities.
    Demonstrates abstract class concept.
    """
    id = models.AutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True
        ordering = ['-created_at']

    def get_display_name(self):
        """
        Abstract method that must be implemented by child classes.
        Returns a display-friendly name for the entity.
        """
        raise NotImplementedError("Subclasses must implement get_display_name()")

    def soft_delete(self):
        """
        Soft delete the entity by setting is_active to False.
        """
        self.is_active = False
        self.save()

    def restore(self):
        """
        Restore a soft-deleted entity.
        """
        self.is_active = True
        self.save()


class Trackable:
    """
    Abstract mixin class for tracking changes.
    Demonstrates multiple inheritance concept.
    """
    
    def get_last_modified_info(self):
        """
        Abstract method to get last modified information.
        """
        raise NotImplementedError("Subclasses must implement get_last_modified_info()")

    def get_creation_info(self):
        """
        Abstract method to get creation information.
        """
        raise NotImplementedError("Subclasses must implement get_creation_info()")


class LivingBeing(BaseEntity, Trackable):
    """
    Abstract class for living beings (humans and animals).
    Demonstrates multiple inheritance from BaseEntity and Trackable.
    """
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField(null=True, blank=True)
    gender = models.CharField(
        max_length=20,
        choices=[
            ('male', 'Male'),
            ('female', 'Female'),
            ('other', 'Other'),
        ],
        null=True,
        blank=True
    )
    description = models.TextField(blank=True, null=True)

    class Meta:
        abstract = True

    def get_last_modified_info(self):
        """
        Implementation of Trackable abstract method.
        """
        return {
            'last_modified': self.updated_at,
            'is_active': self.is_active
        }

    def get_creation_info(self):
        """
        Implementation of Trackable abstract method.
        """
        return {
            'created_at': self.created_at,
            'age_at_creation': self.age
        }

    def get_type(self):
        """
        Abstract method to get the type of living being.
        """
        raise NotImplementedError("Subclasses must implement get_type()")

    def calculate_age_in_months(self):
        """
        Calculate age in months.
        """
        if self.age is not None:
            return self.age * 12
        return None

    def __str__(self):
        return f"{self.name} ({self.__class__.__name__})"

