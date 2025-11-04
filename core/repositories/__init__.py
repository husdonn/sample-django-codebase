"""
Repository layer for data access.
"""
from .base_repository import BaseRepository
from .person_repository import PersonRepository
from .animal_repository import AnimalRepository

__all__ = [
    'BaseRepository',
    'PersonRepository',
    'AnimalRepository',
]

