"""
Controllers (Views) layer for handling HTTP requests.
"""
from .person_controller import PersonController
from .animal_controller import AnimalController

__all__ = [
    'PersonController',
    'AnimalController',
]

