#!/bin/bash
# Setup script for all three approaches

echo "🚀 Setting up IBM watsonx Orchestrate - All Approaches"
echo ""

# Activate venv
source venv/bin/activate

echo "📦 Installing dependencies from requirements.txt..."
echo ""

# Install all dependencies
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "Now you can run any approach:"
echo "  • ADK:     cd 01_adk_original && python agent.py"
echo "  • Docker:  cd 02_docker_setup/deployment && ./setup-hackathon.sh"
echo "  • FastAPI: cd 03_fastapi_server && ./run_server.sh"
echo ""
echo "Remember to activate venv: source venv/bin/activate"
