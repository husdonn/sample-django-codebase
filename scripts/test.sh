#!/bin/bash

# Test script for Django project
echo "🧪 Running tests..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run Django tests
python manage.py test core --verbosity=2

echo "✅ Tests complete!"

