#!/bin/bash

# Docker stop script
echo "🛑 Stopping Docker containers..."

# Stop the containers
docker-compose down

echo "✅ Containers stopped successfully!"

