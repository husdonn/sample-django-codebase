#!/bin/bash

# Migration script
echo "🔧 Running Django migrations..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Create migrations
echo "📝 Creating migrations..."
python manage.py makemigrations

# Apply migrations
echo "⚙️ Applying migrations..."
python manage.py migrate

echo "✅ Migrations complete!"

