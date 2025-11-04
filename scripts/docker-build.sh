#!/bin/bash

# Docker build script
echo "🐳 Building Docker image..."

# Build the Docker image
docker-compose build

echo "✅ Docker image built successfully!"
echo "🏃 Run './scripts/docker-run.sh' to start the application"

