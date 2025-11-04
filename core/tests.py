"""
Sample tests for the core application.
"""
from django.test import TestCase
from core.models import Person, Animal
from core.services import PersonService, AnimalService
from core.utils import Validator, Formatter, StringHelper


class PersonModelTestCase(TestCase):
    """
    Test cases for Person model.
    """
    
    def setUp(self):
        """
        Set up test data.
        """
        self.person = Person.objects.create(
            name="John Doe",
            email="john@example.com",
            age=30,
            gender="male"
        )

    def test_person_creation(self):
        """
        Test person creation.
        """
        self.assertEqual(self.person.name, "John Doe")
        self.assertEqual(self.person.email, "john@example.com")
        self.assertTrue(self.person.is_active)

    def test_get_display_name(self):
        """
        Test abstract method implementation.
        """
        display_name = self.person.get_display_name()
        self.assertIn("John Doe", display_name)
        self.assertIn("john@example.com", display_name)

    def test_get_type(self):
        """
        Test get_type method.
        """
        self.assertEqual(self.person.get_type(), "person")

    def test_soft_delete(self):
        """
        Test soft delete functionality.
        """
        self.person.soft_delete()
        self.assertFalse(self.person.is_active)


class AnimalModelTestCase(TestCase):
    """
    Test cases for Animal model.
    """
    
    def setUp(self):
        """
        Set up test data.
        """
        self.animal = Animal.objects.create(
            name="Leo",
            species="Lion",
            age=5,
            animal_type="mammal"
        )

    def test_animal_creation(self):
        """
        Test animal creation.
        """
        self.assertEqual(self.animal.name, "Leo")
        self.assertEqual(self.animal.species, "Lion")
        self.assertTrue(self.animal.is_active)

    def test_get_display_name(self):
        """
        Test abstract method implementation.
        """
        display_name = self.animal.get_display_name()
        self.assertIn("Leo", display_name)
        self.assertIn("Lion", display_name)

    def test_get_type(self):
        """
        Test get_type method.
        """
        self.assertEqual(self.animal.get_type(), "animal")


class ValidatorTestCase(TestCase):
    """
    Test cases for Validator utility class (static methods).
    """
    
    def test_validate_email(self):
        """
        Test email validation.
        """
        self.assertTrue(Validator.validate_email("test@example.com"))
        self.assertFalse(Validator.validate_email("invalid-email"))
        self.assertFalse(Validator.validate_email("test@"))

    def test_validate_name(self):
        """
        Test name validation.
        """
        is_valid, error = Validator.validate_name("John Doe")
        self.assertTrue(is_valid)
        self.assertEqual(error, "")
        
        is_valid, error = Validator.validate_name("J")
        self.assertFalse(is_valid)

    def test_validate_age(self):
        """
        Test age validation.
        """
        is_valid, error = Validator.validate_age(30)
        self.assertTrue(is_valid)
        
        is_valid, error = Validator.validate_age(-1)
        self.assertFalse(is_valid)


class FormatterTestCase(TestCase):
    """
    Test cases for Formatter utility class (static methods).
    """
    
    def test_format_response(self):
        """
        Test response formatting.
        """
        response = Formatter.format_response(True, {"id": 1}, "Success")
        self.assertTrue(response['success'])
        self.assertEqual(response['message'], "Success")
        self.assertIn('data', response)

    def test_format_name(self):
        """
        Test name formatting.
        """
        formatted = Formatter.format_name("john doe")
        self.assertEqual(formatted, "John Doe")


class StringHelperTestCase(TestCase):
    """
    Test cases for StringHelper utility class (static methods).
    """
    
    def test_to_uppercase(self):
        """
        Test uppercase conversion.
        """
        self.assertEqual(StringHelper.to_uppercase("hello"), "HELLO")

    def test_truncate(self):
        """
        Test text truncation.
        """
        text = "This is a long text"
        truncated = StringHelper.truncate(text, 10)
        self.assertEqual(len(truncated), 10)
        self.assertTrue(truncated.endswith("..."))


class PersonServiceTestCase(TestCase):
    """
    Test cases for PersonService business logic.
    """
    
    def setUp(self):
        """
        Set up test service.
        """
        self.service = PersonService()

    def test_create_person_success(self):
        """
        Test successful person creation.
        """
        data = {
            'name': 'Jane Doe',
            'email': 'jane@example.com',
            'age': 25
        }
        result = self.service.create_person(data)
        self.assertTrue(result['success'])
        self.assertIn('data', result)

    def test_create_person_invalid_email(self):
        """
        Test person creation with invalid email.
        """
        data = {
            'name': 'Jane Doe',
            'email': 'invalid-email',
            'age': 25
        }
        result = self.service.create_person(data)
        self.assertFalse(result['success'])
        self.assertIn('errors', result)


class AnimalServiceTestCase(TestCase):
    """
    Test cases for AnimalService business logic.
    """
    
    def setUp(self):
        """
        Set up test service.
        """
        self.service = AnimalService()

    def test_create_animal_success(self):
        """
        Test successful animal creation.
        """
        data = {
            'name': 'Max',
            'species': 'Dog',
            'age': 3,
            'animal_type': 'mammal'
        }
        result = self.service.create_animal(data)
        self.assertTrue(result['success'])
        self.assertIn('data', result)

    def test_create_animal_missing_species(self):
        """
        Test animal creation without species.
        """
        data = {
            'name': 'Max',
            'age': 3
        }
        result = self.service.create_animal(data)
        self.assertFalse(result['success'])
        self.assertIn('errors', result)

