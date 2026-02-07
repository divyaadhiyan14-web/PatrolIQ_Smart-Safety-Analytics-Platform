#!/bin/bash
# Build and run PatrolIQ application with Docker

echo "🚔 PatrolIQ - Building Docker Images..."

# Build the image
docker build -f docker/Dockerfile -t patroliq:latest .

if [ $? -eq 0 ]; then
    echo "✅ Docker image built successfully!"
    echo "🚀 Starting containers with docker-compose..."
    docker-compose -f docker/docker-compose.yml up -d
    
    echo "✅ Containers started!"
    echo ""
    echo "📊 Access the applications at:"
    echo "  - PatrolIQ App: http://localhost:8501"
    echo "  - MLflow Tracking: http://localhost:5000"
    echo ""
    echo "📋 View logs: docker-compose -f docker/docker-compose.yml logs -f"
    echo "🛑 Stop containers: docker-compose -f docker/docker-compose.yml down"
else
    echo "❌ Docker build failed!"
    exit 1
fi
