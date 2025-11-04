"""
Person controller for handling HTTP requests.
Following clean architecture: Controller -> Service -> Repository
"""
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from core.services import PersonService


class PersonController(APIView):
    """
    Controller class for Person CRUD operations.
    Demonstrates clean separation of concerns.
    """
    
    def __init__(self, **kwargs):
        """
        Initialize controller with PersonService.
        """
        super().__init__(**kwargs)
        self.service = PersonService()

    def get(self, request, person_id=None):
        """
        Handle GET requests.
        GET /api/persons/ - Get all persons
        GET /api/persons/{id}/ - Get person by ID
        GET /api/persons/?name=... - Search by name
        GET /api/persons/?nationality=... - Filter by nationality
        """
        if person_id:
            # Get single person by ID
            person = self.service.get_person_by_id(person_id)
            if person:
                return Response(
                    self.service._serialize_person(person),
                    status=status.HTTP_200_OK
                )
            return Response(
                {'success': False, 'message': 'Person not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Handle query parameters
        name = request.query_params.get('name', None)
        nationality = request.query_params.get('nationality', None)
        email = request.query_params.get('email', None)
        
        if name:
            # Search by name
            persons = self.service.search_persons_by_name(name)
            return Response(
                {'success': True, 'data': persons, 'count': len(persons)},
                status=status.HTTP_200_OK
            )
        
        if nationality:
            # Filter by nationality
            persons = self.service.get_persons_by_nationality(nationality)
            return Response(
                {'success': True, 'data': persons, 'count': len(persons)},
                status=status.HTTP_200_OK
            )
        
        if email:
            # Get by email
            person = self.service.get_person_by_email(email)
            if person:
                return Response(
                    {'success': True, 'data': self.service._serialize_person(person)},
                    status=status.HTTP_200_OK
                )
            return Response(
                {'success': False, 'message': 'Person not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Get all active persons
        persons = self.service.get_active_persons()
        serialized_data = [self.service._serialize_person(p) for p in persons]
        return Response(
            {'success': True, 'data': serialized_data, 'count': len(serialized_data)},
            status=status.HTTP_200_OK
        )

    def post(self, request):
        """
        Handle POST requests to create a new person.
        POST /api/persons/
        """
        data = request.data
        result = self.service.create_person(data)
        
        if result['success']:
            return Response(result, status=status.HTTP_201_CREATED)
        return Response(result, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, person_id):
        """
        Handle PUT requests to update a person.
        PUT /api/persons/{id}/
        """
        data = request.data
        result = self.service.update_person(person_id, data)
        
        if result['success']:
            return Response(result, status=status.HTTP_200_OK)
        
        if result['message'] == 'Resource not found':
            return Response(result, status=status.HTTP_404_NOT_FOUND)
        
        return Response(result, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, person_id):
        """
        Handle PATCH requests to partially update a person.
        PATCH /api/persons/{id}/
        """
        data = request.data
        result = self.service.update_person(person_id, data)
        
        if result['success']:
            return Response(result, status=status.HTTP_200_OK)
        
        if result['message'] == 'Resource not found':
            return Response(result, status=status.HTTP_404_NOT_FOUND)
        
        return Response(result, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, person_id):
        """
        Handle DELETE requests to delete a person.
        DELETE /api/persons/{id}/?soft=true - Soft delete (default)
        DELETE /api/persons/{id}/?soft=false - Hard delete
        """
        soft_delete = request.query_params.get('soft', 'true').lower() == 'true'
        result = self.service.delete_person(person_id, soft=soft_delete)
        
        if result['success']:
            return Response(result, status=status.HTTP_200_OK)
        
        return Response(result, status=status.HTTP_404_NOT_FOUND)


class PersonStatsController(APIView):
    """
    Controller for person statistics.
    """
    
    def __init__(self, **kwargs):
        """
        Initialize controller with PersonService.
        """
        super().__init__(**kwargs)
        self.service = PersonService()

    def get(self, request):
        """
        Handle GET requests for statistics.
        GET /api/persons/stats/
        """
        stats = self.service.get_statistics()
        return Response(
            {'success': True, 'data': stats},
            status=status.HTTP_200_OK
        )

