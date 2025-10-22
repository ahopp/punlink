#!/bin/bash
# PunLink - Quick Start Script

echo "🔗 PunLink - The URL Shortener with Dad Joke Energy"
echo ""
echo "Choose how to run PunLink:"
echo "1) Docker Compose (recommended)"
echo "2) Docker"
echo "3) Local Python"
echo ""
read -p "Enter your choice (1-3): " choice

case $choice in
    1)
        echo "Starting with Docker Compose..."
        docker-compose up -d
        echo ""
        echo "✅ PunLink is running at http://localhost:5000"
        echo "📊 Stats available at http://localhost:5000/stats"
        echo ""
        echo "To stop: docker-compose down"
        ;;
    2)
        echo "Building Docker image..."
        docker build -t punlink .
        echo "Starting container..."
        docker run -d -p 5000:5000 --name punlink punlink
        echo ""
        echo "✅ PunLink is running at http://localhost:5000"
        echo "📊 Stats available at http://localhost:5000/stats"
        echo ""
        echo "To stop: docker stop punlink && docker rm punlink"
        ;;
    3)
        echo "Installing dependencies..."
        pip install -r requirements.txt
        echo "Starting Flask app..."
        python app/app.py
        ;;
    *)
        echo "Invalid choice. Exiting."
        exit 1
        ;;
esac
