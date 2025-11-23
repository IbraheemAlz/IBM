#!/bin/bash
# Quick Start Deployment Script for IBM watsonx Orchestrate
# This script automates the entire deployment process

set -e

echo "🚀 AI PMO Agent - Quick Start Deployment"
echo "========================================"
echo ""

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "⚠️  Virtual environment not detected"
    echo "🔧 Activating virtual environment..."
    source ../venv/bin/activate || {
        echo "❌ Failed to activate venv"
        echo "Please run: source ../venv/bin/activate"
        exit 1
    }
fi

echo "✅ Virtual environment active: $VIRTUAL_ENV"
echo ""

# Verify orchestrate is available
if ! command -v orchestrate &> /dev/null; then
    echo "❌ orchestrate command not found"
    echo "Installing ibm-watsonx-orchestrate..."
    pip install --upgrade ibm-watsonx-orchestrate
fi

echo "✅ orchestrate CLI ready"
echo ""

# Check if environment is configured
echo "🔍 Checking watsonx Orchestrate environment..."
if orchestrate env list | grep -q "local"; then
    echo "✅ Environment 'local' exists"
    orchestrate env select --name local
else
    echo "🔧 Creating local environment..."
    orchestrate env add --name local --type local
    orchestrate env select --name local
fi

echo ""
echo "📋 Current environment:"
orchestrate env list
echo ""

# Ask user if they want to start the server
read -p "Do you want to start the Orchestrate server? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🚀 Starting Orchestrate server..."
    orchestrate server start -e ../.env --detach || {
        echo "⚠️  Server might already be running or there's an issue"
        echo "You can try: orchestrate server stop && orchestrate server start -e ../.env"
    }
    sleep 3
fi

echo ""
echo "📦 Installing Python dependencies..."
pip install -q -r tools/requirements.txt
echo "✅ Dependencies installed"
echo ""

# Run verification
echo "🔍 Running pre-deployment verification..."
./verify-deployment.sh || {
    echo ""
    echo "⚠️  Some checks failed, but continuing with deployment..."
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
}

echo ""
read -p "Ready to deploy? This will import agents, tools, and knowledge base. (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Deployment cancelled"
    exit 0
fi

echo ""
echo "🚀 Starting deployment..."
./import-all.sh

echo ""
echo "=================================================="
echo "✅ DEPLOYMENT SUCCESSFUL!"
echo "=================================================="
echo ""
echo "🎯 Next Steps:"
echo ""
echo "1. Start the chat interface:"
echo "   orchestrate chat start"
echo ""
echo "2. Select 'ai_pmo_agent' from the list"
echo ""
echo "3. Try these commands:"
echo "   • List all projects"
echo "   • Create a bug ticket: Login button not working"
echo "   • Run triage workflow"
echo "   • What are the SLA policies?"
echo ""
echo "📚 Documentation:"
echo "   • Deployment Guide: ./README.md"
echo "   • Project Status: ../DEPLOYMENT_COMPLETE.md"
echo ""
