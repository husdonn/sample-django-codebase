#!/bin/bash

# Docker run script
echo "🐳 Starting Docker containers..."

# Start the containers
docker-compose up -d

echo "✅ Containers started successfully!"
echo "🌐 Application running at http://localhost:8000"
echo "📊 View logs with: docker-compose logs -f"
echo "🛑 Stop containers with: docker-compose down"

