#!/bin/bash
# Hackathon-Specific Setup Script for Hybrid Deployment
# This configures the cloud connection for the hackathon environment

set -e

echo "=================================================="
echo "IBM watsonx Orchestrate - Hackathon Setup"
echo "Hybrid Deployment: Cloud UI + Local Tools"
echo "=================================================="
echo ""

# Activate venv if not already active
if [ -z "$VIRTUAL_ENV" ]; then
    echo "🔧 Activating virtual environment..."
    source ../venv/bin/activate
fi

echo "✅ Virtual environment active"
echo ""

# Load environment variables
if [ ! -f "../.env" ]; then
    echo "❌ Error: .env file not found"
    exit 1
fi

source ../.env
echo "✅ Environment variables loaded"
echo ""

# Check required variables
echo "🔍 Checking credentials..."
REQUIRED_VARS=(
    "IBM_CLOUD_API_KEY"
    "WATSONX_PROJECT_ID"
    "WATSONX_URL"
    "PLANE_API_KEY"
    "STT_API_KEY"
)

for var in "${REQUIRED_VARS[@]}"; do
    if [ -z "${!var}" ]; then
        echo "  ❌ Missing: $var"
        exit 1
    else
        echo "  ✅ $var"
    fi
done
echo ""

# Configure cloud environment
echo "🌩️  Configuring watsonx Orchestrate cloud environment..."
echo "-----------------------------------"

# Check if environment already exists
if orchestrate env list 2>/dev/null | grep -q "hackathon_cloud"; then
    echo "⚠️  Environment 'hackathon_cloud' already exists"
    read -p "Do you want to recreate it? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        orchestrate env remove --name hackathon_cloud || true
    else
        echo "Using existing environment"
        orchestrate env activate hackathon_cloud
        echo "✅ Environment activated"
        echo ""
        read -p "Proceed to import agents and tools? (y/n) " -n 1 -r
        echo
        if [[ ! $REPLY =~ ^[Yy]$ ]]; then
            exit 0
        fi
        echo ""
        echo "📦 Importing agent and tools..."
        ./import-all.sh
        exit 0
    fi
fi

# Add new environment
echo "Creating cloud environment..."
orchestrate env add \
  --name hackathon_cloud \
  --url "$WATSONX_URL" \
  --activate

echo "✅ Cloud environment configured and activated"
echo ""

# Show current environment
echo "📋 Current environment:"
orchestrate env list
echo ""

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install -q -r tools/requirements.txt
echo "✅ Dependencies installed"
echo ""

# Ask to proceed with import
read -p "Ready to import agent and tools to the cloud? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Setup complete. Run ./import-all.sh when ready."
    exit 0
fi

echo ""
echo "📤 Importing agent and tools to cloud..."
./import-all.sh

echo ""
echo "=================================================="
echo "✅ HACKATHON SETUP COMPLETE!"
echo "=================================================="
echo ""
echo "🚀 Next Step: Start the Local Tool Server"
echo ""
echo "Run this command (in a separate terminal):"
echo ""
echo "    cd /home/ibrahim/Desktop/code/IBM"
echo "    source venv/bin/activate"
echo "    orchestrate server start --env-file .env"
echo ""
echo "⚠️  KEEP THAT TERMINAL RUNNING during your demo!"
echo ""
echo "Then access the cloud UI in your browser:"
echo "    https://watsonx-orchestrate.cloud.ibm.com"
echo ""
echo "📹 Demo Tip: Show both the cloud UI and your"
echo "    local terminal side-by-side in your video!"
echo ""
