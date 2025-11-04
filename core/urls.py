"""
URL routing configuration for core app.
Routes -> Controllers pattern.
"""
from django.urls import path
from core.controllers import PersonController, AnimalController
from core.controllers.person_controller import PersonStatsController
from core.controllers.animal_controller import AnimalStatsController

app_name = 'core'

urlpatterns = [
    # Person routes
    path('persons/', PersonController.as_view(), name='person-list'),
    path('persons/<int:person_id>/', PersonController.as_view(), name='person-detail'),
    path('persons/stats/', PersonStatsController.as_view(), name='person-stats'),
    
    # Animal routes
    path('animals/', AnimalController.as_view(), name='animal-list'),
    path('animals/<int:animal_id>/', AnimalController.as_view(), name='animal-detail'),
    path('animals/stats/', AnimalStatsController.as_view(), name='animal-stats'),
]

