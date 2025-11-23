#!/bin/bash
# Run the FastAPI server

echo "🚀 Starting FastAPI Server..."
echo "📍 Server will be available at: http://localhost:8000"
echo "📖 API Documentation: http://localhost:8000/docs"
echo "📄 OpenAPI Spec: http://localhost:8000/openapi.json"
echo ""

# Run uvicorn with hot reload
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
