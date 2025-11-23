#!/bin/bash
# Import all components to IBM watsonx Orchestrate
# This script imports tools, knowledge bases, and agents for the AI PMO Agent

set -e  # Exit on error

echo "=================================================="
echo "IBM watsonx Orchestrate - AI PMO Agent Deployment"
echo "=================================================="
echo ""

# Check if orchestrate CLI is available
if ! command -v orchestrate &> /dev/null; then
    echo "❌ Error: 'orchestrate' CLI not found."
    echo "Please install it with: pip install ibm-watsonx-orchestrate"
    exit 1
fi

echo "✅ Orchestrate CLI found"
echo ""

# Step 1: Import Tools
echo "📦 Step 1/3: Importing Tools..."
echo "-----------------------------------"

TOOLS=(
    "plane_tools.py"
    "voice_tools.py"
    "workflow_tools.py"
    "general_tools.py"
    "slack_tools.py"
    "gmail_tools.py"
)

for tool in "${TOOLS[@]}"; do
    echo "  → Importing $tool..."
    orchestrate tools import -f tools/$tool --kind python
done

echo "✅ All tools imported successfully"
echo ""

# Step 2: Import Knowledge Base
echo "📚 Step 2/3: Importing Knowledge Base..."
echo "-----------------------------------"
echo "  → Importing technova_pmo_kb..."
orchestrate knowledge-bases import -f knowledge_base/technova_pmo_kb.yaml

echo "✅ Knowledge base imported successfully"
echo ""

# Step 3: Import Agent
echo "🤖 Step 3/3: Importing AI PMO Agent..."
echo "-----------------------------------"
echo "  → Importing ai_pmo_agent..."
orchestrate agents import -f agents/ai_pmo_agent.yaml

echo "✅ Agent imported successfully"
echo ""

# List all agents to confirm
echo "📋 Verifying Deployment..."
echo "-----------------------------------"
orchestrate agents list

echo ""
echo "=================================================="
echo "✅ Deployment Complete!"
echo "=================================================="
echo ""
echo "🎯 HACKATHON HYBRID DEPLOYMENT:"
echo "Your agent is now registered in the cloud!"
echo ""
echo "Next Steps:"
echo ""
echo "1. Start the local tool server (KEEP THIS RUNNING!):"
echo "   cd .."
echo "   orchestrate server start --env-file .env"
echo ""
echo "2. Access the cloud UI in your browser:"
echo "   https://watsonx-orchestrate.cloud.ibm.com"
echo "   (or your hackathon-provided URL)"
echo ""
echo "3. Select 'ai_pmo_agent' and test with:"
echo "   - 'List all projects'"
echo "   - 'Create a bug ticket for login issue'"
echo "   - 'Run triage workflow'"
echo ""
echo "📹 For your demo video:"
echo "   Show the cloud UI + your local terminal side-by-side"
echo "   to prove tools execute on your machine!"
echo ""
