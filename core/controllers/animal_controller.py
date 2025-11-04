"""
Animal controller for handling HTTP requests.
Following clean architecture: Controller -> Service -> Repository
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.services import AnimalService


class AnimalController(APIView):
    """
    Controller class for Animal CRUD operations.
    Demonstrates clean separation of concerns.
    """
    
    def __init__(self, **kwargs):
        """
        Initialize controller with AnimalService.
        """
        super().__init__(**kwargs)
        self.service = AnimalService()

    def get(self, request, animal_id=None):
        """
        Handle GET requests.
        GET /api/animals/ - Get all animals
        GET /api/animals/{id}/ - Get animal by ID
        GET /api/animals/?name=... - Search by name
        GET /api/animals/?species=... - Filter by species
        GET /api/animals/?type=... - Filter by animal type
        """
        if animal_id:
            # Get single animal by ID
            animal = self.service.get_animal_by_id(animal_id)
            if animal:
                return Response(
                    self.service._serialize_animal(animal),
                    status=status.HTTP_200_OK
                )
            return Response(
                {'success': False, 'message': 'Animal not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Handle query parameters
        name = request.query_params.get('name', None)
        species = request.query_params.get('species', None)
        animal_type = request.query_params.get('type', None)
        
        if name:
            # Search by name
            animals = self.service.search_animals_by_name(name)
            return Response(
                {'success': True, 'data': animals, 'count': len(animals)},
                status=status.HTTP_200_OK
            )
        
        if species:
            # Filter by species
            animals = self.service.get_animals_by_species(species)
            return Response(
                {'success': True, 'data': animals, 'count': len(animals)},
                status=status.HTTP_200_OK
            )
        
        if animal_type:
            # Filter by type
            animals = self.service.get_animals_by_type(animal_type)
            return Response(
                {'success': True, 'data': animals, 'count': len(animals)},
                status=status.HTTP_200_OK
            )
        
        # Get all active animals
        animals = self.service.get_active_animals()
        serialized_data = [self.service._serialize_animal(a) for a in animals]
        return Response(
            {'success': True, 'data': serialized_data, 'count': len(serialized_data)},
            status=status.HTTP_200_OK
        )

    def post(self, request):
        """
        Handle POST requests to create a new animal.
        POST /api/animals/
        """
        data = request.data
        result = self.service.create_animal(data)
        
        if result['success']:
            return Response(result, status=status.HTTP_201_CREATED)
        return Response(result, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, animal_id):
        """
        Handle PUT requests to update an animal.
        PUT /api/animals/{id}/
        """
        data = request.data
        result = self.service.update_animal(animal_id, data)
        
        if result['success']:
            return Response(result, status=status.HTTP_200_OK)
        
        if result['message'] == 'Resource not found':
            return Response(result, status=status.HTTP_404_NOT_FOUND)
        
        return Response(result, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, animal_id):
        """
        Handle PATCH requests to partially update an animal.
        PATCH /api/animals/{id}/
        """
        data = request.data
        result = self.service.update_animal(animal_id, data)
        
        if result['success']:
            return Response(result, status=status.HTTP_200_OK)
        
        if result['message'] == 'Resource not found':
            return Response(result, status=status.HTTP_404_NOT_FOUND)
        
        return Response(result, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, animal_id):
        """
        Handle DELETE requests to delete an animal.
        DELETE /api/animals/{id}/?soft=true - Soft delete (default)
        DELETE /api/animals/{id}/?soft=false - Hard delete
        """
        soft_delete = request.query_params.get('soft', 'true').lower() == 'true'
        result = self.service.delete_animal(animal_id, soft=soft_delete)
        
        if result['success']:
            return Response(result, status=status.HTTP_200_OK)
        
        return Response(result, status=status.HTTP_404_NOT_FOUND)


class AnimalStatsController(APIView):
    """
    Controller for animal statistics.
    """
    
    def __init__(self, **kwargs):
        """
        Initialize controller with AnimalService.
        """
        super().__init__(**kwargs)
        self.service = AnimalService()

    def get(self, request):
        """
        Handle GET requests for statistics.
        GET /api/animals/stats/
        """
        stats = self.service.get_statistics()
        return Response(
            {'success': True, 'data': stats},
            status=status.HTTP_200_OK
        )

