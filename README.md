# Django Sample CRUD Project

A comprehensive Django REST API project demonstrating clean architecture with Person and Animal models, featuring inheritance, abstract classes, and CRUD operations.

## 🎯 Features

### Architecture
- **Clean Architecture**: Routes → Controllers → Services → Repositories
- **Separation of Concerns**: Clear separation between layers
- **Abstract Classes**: Base classes with abstract methods
- **Inheritance**: Single and multiple inheritance patterns
- **Global Variables**: Centralized constants and configuration
- **Static Methods**: Utility functions without instance state

### Models
- **Person**: Base person model with email, phone, address
- **Employee**: Inherits from Person, adds employee-specific fields
- **Customer**: Inherits from Person, adds customer-specific fields
- **Animal**: Base animal model with species, breed, type
- **Pet**: Inherits from Animal, adds owner and vaccination info
- **WildAnimal**: Inherits from Animal, adds habitat and conservation status

### API Features
- Full CRUD operations (Create, Read, Update, Delete)
- Soft delete and restore functionality
- Search and filtering capabilities
- Data validation
- Statistics endpoints
- RESTful API design

## 📁 Project Structure

```
sample-django-codebase/
├── config/                      # Django configuration
│   ├── __init__.py
│   ├── settings.py             # Settings with environment variables
│   ├── urls.py                 # Main URL routing
│   ├── wsgi.py
│   └── asgi.py
├── core/                        # Main application
│   ├── models/                 # Data models
│   │   ├── base.py            # Abstract base classes
│   │   ├── person.py          # Person models (inheritance)
│   │   └── animal.py          # Animal models (inheritance)
│   ├── repositories/           # Data access layer
│   │   ├── base_repository.py # Abstract repository
│   │   ├── person_repository.py
│   │   └── animal_repository.py
│   ├── services/               # Business logic layer
│   │   ├── person_service.py
│   │   └── animal_service.py
│   ├── controllers/            # Request handling layer
│   │   ├── person_controller.py
│   │   └── animal_controller.py
│   ├── utils/                  # Utility functions
│   │   ├── validators.py      # Static validation methods
│   │   ├── formatters.py      # Static formatting methods
│   │   └── helpers.py         # Static helper methods
│   ├── constants.py            # Global variables
│   ├── urls.py                 # App URL routing
│   └── admin.py                # Admin configuration
├── scripts/                     # Utility scripts
│   ├── setup.sh                # Initial setup
│   ├── run.sh                  # Run development server
│   ├── migrate.sh              # Run migrations
│   ├── test.sh                 # Run tests
│   ├── docker-build.sh         # Build Docker image
│   ├── docker-run.sh           # Run Docker containers
│   └── docker-stop.sh          # Stop Docker containers
├── Dockerfile                   # Docker configuration
├── docker-compose.yml          # Docker Compose configuration
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables
├── .env.example               # Environment variables template
├── manage.py                   # Django management script
└── README.md                   # This file
```

## 🚀 Quick Start

### Option 1: Local Setup

1. **Clone and navigate to the project:**
```bash
cd sample-django-codebase
```

2. **Run setup script:**
```bash
chmod +x scripts/*.sh
./scripts/setup.sh
```

3. **Start the development server:**
```bash
./scripts/run.sh
```

The API will be available at `http://127.0.0.1:8000`

### Option 2: Docker Setup

1. **Build Docker image:**
```bash
chmod +x scripts/*.sh
./scripts/docker-build.sh
```

2. **Start containers:**
```bash
./scripts/docker-run.sh
```

3. **Access the application:**
- API: `http://localhost:8000`
- Admin: `http://localhost:8000/admin`

4. **Stop containers:**
```bash
./scripts/docker-stop.sh
```

## 📚 API Endpoints

### Person Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/persons/` | Get all persons |
| GET | `/api/persons/{id}/` | Get person by ID |
| GET | `/api/persons/?name=...` | Search by name |
| GET | `/api/persons/?nationality=...` | Filter by nationality |
| GET | `/api/persons/?email=...` | Get by email |
| POST | `/api/persons/` | Create new person |
| PUT | `/api/persons/{id}/` | Update person |
| PATCH | `/api/persons/{id}/` | Partially update person |
| DELETE | `/api/persons/{id}/` | Delete person |
| GET | `/api/persons/stats/` | Get statistics |

### Animal Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/animals/` | Get all animals |
| GET | `/api/animals/{id}/` | Get animal by ID |
| GET | `/api/animals/?name=...` | Search by name |
| GET | `/api/animals/?species=...` | Filter by species |
| GET | `/api/animals/?type=...` | Filter by type |
| POST | `/api/animals/` | Create new animal |
| PUT | `/api/animals/{id}/` | Update animal |
| PATCH | `/api/animals/{id}/` | Partially update animal |
| DELETE | `/api/animals/{id}/` | Delete animal |
| GET | `/api/animals/stats/` | Get statistics |

## 📝 Example API Usage

### Create a Person

```bash
curl -X POST http://localhost:8000/api/persons/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "age": 30,
    "gender": "male",
    "phone": "1234567890",
    "nationality": "USA"
  }'
```

### Create an Animal

```bash
curl -X POST http://localhost:8000/api/animals/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Leo",
    "species": "Lion",
    "age": 5,
    "gender": "male",
    "animal_type": "mammal",
    "weight": 190.5
  }'
```

### Get All Persons

```bash
curl http://localhost:8000/api/persons/
```

### Update a Person

```bash
curl -X PATCH http://localhost:8000/api/persons/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "age": 31
  }'
```

### Delete a Person (Soft Delete)

```bash
curl -X DELETE http://localhost:8000/api/persons/1/?soft=true
```

## 🔑 Key Concepts Demonstrated

### 1. Abstract Classes
- `BaseEntity`: Abstract base for all entities
- `Trackable`: Abstract mixin for tracking
- `LivingBeing`: Abstract class combining multiple inheritance
- `BaseRepository`: Abstract repository with abstract methods

### 2. Inheritance
- **Single Inheritance**: `Person` → `Employee`, `Customer`
- **Multiple Inheritance**: `LivingBeing` inherits from `BaseEntity` and `Trackable`
- **Inheritance Chain**: `BaseEntity` → `LivingBeing` → `Person` → `Employee`

### 3. Abstract Methods
- `get_display_name()`: Must be implemented by all entities
- `get_type()`: Must be implemented by living beings
- `get_model()`: Must be implemented by repositories

### 4. Static Methods
- `Validator`: Email, name, phone validation
- `Formatter`: Response formatting, date formatting
- `DateHelper`: Date calculations and checks
- `StringHelper`: String manipulation utilities

### 5. Global Variables
- `constants.py`: Centralized constants and messages
- Environment variables in `.env` file

### 6. Functions and Classes
- Service functions for business logic
- Repository methods for data access
- Controller methods for request handling
- Utility functions in helper classes

## 🛠️ Environment Variables

Create a `.env` file based on `.env.example`:

```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

APP_NAME=Sample Django CRUD
APP_VERSION=1.0.0
DEFAULT_PAGE_SIZE=10
MAX_PAGE_SIZE=100
```

## 📊 Database Schema

The project uses the following models:

- **BaseEntity** (Abstract): id, created_at, updated_at, is_active
- **LivingBeing** (Abstract): name, age, gender, description
- **Person**: email, phone, address, date_of_birth, nationality
- **Employee**: employee_id, department, position, salary, hire_date
- **Customer**: customer_id, membership_level, loyalty_points
- **Animal**: species, breed, color, weight, animal_type
- **Pet**: owner_name, owner_contact, microchip_id, vaccination_status
- **WildAnimal**: habitat, conservation_status, location_found, tracking_id

## 🧪 Running Tests

```bash
./scripts/test.sh
```

Or with Docker:

```bash
docker-compose exec web python manage.py test
```

## 📋 Requirements

- Python 3.11+
- Django 4.2+
- Django REST Framework 3.14+
- PostgreSQL (for production) or SQLite (for development)
- Docker & Docker Compose (optional)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is open-source and available under the MIT License.

## 👥 Authors

Sample Django CRUD Project

## 🙏 Acknowledgments

- Django Framework
- Django REST Framework
- Python Community

