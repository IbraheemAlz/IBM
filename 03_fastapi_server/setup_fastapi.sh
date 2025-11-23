#!/bin/bash
# Setup script for FastAPI server

echo "🚀 Setting up FastAPI Server for IBM watsonx Orchestrate..."

# Install required dependencies
echo "📦 Installing dependencies..."
pip install -r fastapi_requirements.txt

# Verify installation
echo "✅ Verifying installation..."
python3 -c "import fastapi; import uvicorn; print('FastAPI:', fastapi.__version__); print('Uvicorn:', uvicorn.__version__)"

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Make sure your .env file has all required API keys"
echo "2. Run: ./run_server.sh"
echo "3. In a separate terminal, run: ./expose_ngrok.sh"
