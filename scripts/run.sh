#!/bin/bash

# Run script for Django development server
echo "🚀 Starting Django development server..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run migrations (in case there are new ones)
echo "🔧 Running migrations..."
python manage.py migrate

# Start development server
echo "🌐 Starting server at http://127.0.0.1:8000"
python manage.py runserver

