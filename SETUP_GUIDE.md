# Quick Setup Guide

## Prerequisites

- Python 3.11 or higher
- pip (Python package manager)
- Git (optional)
- Docker & Docker Compose (optional, for Docker setup)

## Setup Instructions

### Method 1: Quick Local Setup

```bash
# 1. Navigate to project directory
cd sample-django-codebase

# 2. Run the automated setup script
chmod +x scripts/*.sh
./scripts/setup.sh

# 3. Start the development server
./scripts/run.sh
```

The API will be available at `http://127.0.0.1:8000`

### Method 2: Manual Local Setup

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 3. Copy environment file
cp .env.example .env

# 4. Run migrations
python manage.py makemigrations
python manage.py migrate

# 5. Create superuser (optional)
python manage.py createsuperuser

# 6. Start server
python manage.py runserver
```

### Method 3: Docker Setup

```bash
# 1. Build Docker image
./scripts/docker-build.sh

# 2. Start containers
./scripts/docker-run.sh

# 3. The application will be running at http://localhost:8000

# 4. Stop containers when done
./scripts/docker-stop.sh
```

## Testing the API

### Using curl

**Create a Person:**
```bash
curl -X POST http://localhost:8000/api/persons/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "age": 30,
    "gender": "male"
  }'
```

**Get All Persons:**
```bash
curl http://localhost:8000/api/persons/
```

**Create an Animal:**
```bash
curl -X POST http://localhost:8000/api/animals/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Leo",
    "species": "Lion",
    "age": 5,
    "animal_type": "mammal"
  }'
```

**Get All Animals:**
```bash
curl http://localhost:8000/api/animals/
```

### Using Python Requests

```python
import requests

# Create a person
response = requests.post('http://localhost:8000/api/persons/', json={
    'name': 'Jane Doe',
    'email': 'jane@example.com',
    'age': 28,
    'gender': 'female'
})
print(response.json())

# Get all persons
response = requests.get('http://localhost:8000/api/persons/')
print(response.json())
```

### Using Django Admin

1. Create a superuser:
```bash
python manage.py createsuperuser
```

2. Access admin panel:
```
http://localhost:8000/admin
```

## Available Scripts

| Script | Description |
|--------|-------------|
| `./scripts/setup.sh` | Initial project setup |
| `./scripts/run.sh` | Start development server |
| `./scripts/migrate.sh` | Run database migrations |
| `./scripts/test.sh` | Run tests |
| `./scripts/docker-build.sh` | Build Docker image |
| `./scripts/docker-run.sh` | Start Docker containers |
| `./scripts/docker-stop.sh` | Stop Docker containers |

## Project Features Demonstrated

### 1. **Abstract Classes**
- Located in `core/models/base.py`
- `BaseEntity`: Base abstract class for all models
- `Trackable`: Abstract mixin interface
- `LivingBeing`: Abstract class with multiple inheritance

### 2. **Inheritance**
- **Single Inheritance:**
  - `Person` inherits from `LivingBeing`
  - `Animal` inherits from `LivingBeing`
  - `Employee` inherits from `Person`
  - `Customer` inherits from `Person`
  - `Pet` inherits from `Animal`
  - `WildAnimal` inherits from `Animal`

- **Multiple Inheritance:**
  - `LivingBeing` inherits from both `BaseEntity` and `Trackable`

### 3. **Abstract Methods**
- `get_display_name()`: Must be implemented by all entities
- `get_type()`: Must be implemented by all living beings
- `get_last_modified_info()`: From Trackable interface
- `get_creation_info()`: From Trackable interface
- `get_model()`: Must be implemented by all repositories

### 4. **Static Methods**
- Located in `core/utils/`
- `Validator.validate_email()`: Email validation
- `Validator.validate_name()`: Name validation
- `Formatter.format_response()`: Response formatting
- `StringHelper.truncate()`: String manipulation
- `DateHelper.calculate_age_from_birthdate()`: Date calculations

### 5. **Global Variables**
- Located in `core/constants.py`
- Application constants
- Status codes
- Validation limits
- Response messages

### 6. **Clean Architecture**
- **Routes** (`core/urls.py`): URL routing
- **Controllers** (`core/controllers/`): Request handling
- **Services** (`core/services/`): Business logic
- **Repositories** (`core/repositories/`): Data access
- **Models** (`core/models/`): Data structure
- **Utils** (`core/utils/`): Helper functions

## Environment Variables

Edit `.env` file to configure:

```env
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Settings
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

# Application Settings
APP_NAME=Sample Django CRUD
APP_VERSION=1.0.0
DEFAULT_PAGE_SIZE=10
MAX_PAGE_SIZE=100
```

## Running Tests

```bash
# Using the test script
./scripts/test.sh

# Or directly with Django
python manage.py test core

# With verbose output
python manage.py test core --verbosity=2

# Run specific test
python manage.py test core.tests.PersonModelTestCase
```

## Troubleshooting

### Port Already in Use
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9
```

### Migration Issues
```bash
# Reset migrations
python manage.py migrate --fake core zero
python manage.py migrate
```

### Docker Issues
```bash
# Stop all containers
docker-compose down

# Remove volumes
docker-compose down -v

# Rebuild from scratch
docker-compose build --no-cache
```

## API Documentation

Full API documentation is available in the `README.md` file.

Quick reference:
- Person CRUD: `/api/persons/`
- Animal CRUD: `/api/animals/`
- Person Stats: `/api/persons/stats/`
- Animal Stats: `/api/animals/stats/`
- Admin Panel: `/admin/`

## Next Steps

1. Explore the codebase structure
2. Review the models in `core/models/`
3. Understand the repository pattern in `core/repositories/`
4. Check the service layer in `core/services/`
5. Examine the controllers in `core/controllers/`
6. Test the API endpoints
7. Add your own features!

## Support

For issues or questions, refer to the main `README.md` file for detailed documentation.

