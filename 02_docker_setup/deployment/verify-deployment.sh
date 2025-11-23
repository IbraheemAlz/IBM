#!/bin/bash
# Pre-Deployment Verification Script
# Checks if all requirements are met before deployment

echo "=================================================="
echo "IBM watsonx Orchestrate - Pre-Deployment Check"
echo "=================================================="
echo ""

ERRORS=0

# Check 1: Python version
echo "✓ Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
if python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)"; then
    echo "  ✅ Python $PYTHON_VERSION (>= 3.8 required)"
else
    echo "  ❌ Python $PYTHON_VERSION - Need Python 3.8 or higher"
    ERRORS=$((ERRORS + 1))
fi

# Check 2: Node.js (for MCP server)
echo "✓ Checking Node.js..."
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo "  ✅ Node.js $NODE_VERSION"
else
    echo "  ❌ Node.js not found - Required for Plane MCP server"
    ERRORS=$((ERRORS + 1))
fi

# Check 3: Orchestrate CLI
echo "✓ Checking IBM watsonx Orchestrate CLI..."
if command -v orchestrate &> /dev/null; then
    echo "  ✅ Orchestrate CLI installed"
else
    echo "  ❌ Orchestrate CLI not found"
    echo "     Install with: pip install ibm-watsonx-orchestrate"
    ERRORS=$((ERRORS + 1))
fi

# Check 4: Environment variables
echo "✓ Checking environment variables..."

if [ -f "../.env" ]; then
    echo "  ✅ .env file found"
    
    # Check required variables
    source ../.env 2>/dev/null
    
    REQUIRED_VARS=(
        "PLANE_API_KEY"
        "PLANE_API_HOST_URL"
        "PLANE_WORKSPACE_SLUG"
        "IBM_CLOUD_API_KEY"
        "WATSONX_PROJECT_ID"
        "STT_API_KEY"
        "STT_URL"
    )
    
    for var in "${REQUIRED_VARS[@]}"; do
        if [ -z "${!var}" ]; then
            echo "  ❌ Missing: $var"
            ERRORS=$((ERRORS + 1))
        else
            echo "  ✅ $var is set"
        fi
    done
else
    echo "  ❌ .env file not found"
    ERRORS=$((ERRORS + 1))
fi

# Check 5: Deployment files
echo "✓ Checking deployment files..."
REQUIRED_FILES=(
    "agents/ai_pmo_agent.yaml"
    "tools/plane_tools.py"
    "tools/voice_tools.py"
    "tools/workflow_tools.py"
    "tools/general_tools.py"
    "tools/slack_tools.py"
    "tools/gmail_tools.py"
    "tools/requirements.txt"
    "knowledge_base/technova_pmo_kb.yaml"
    "import-all.sh"
)

for file in "${REQUIRED_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✅ $file"
    else
        echo "  ❌ Missing: $file"
        ERRORS=$((ERRORS + 1))
    fi
done

# Check 6: Knowledge base documents
echo "✓ Checking knowledge base documents..."
KB_FILES=(
    "../knowledge_base/01_PMO_Standard_Operating_Procedures.txt"
    "../knowledge_base/02_Quality_Assurance_Guidelines.txt"
    "../knowledge_base/03_Agile_User_Stories_Guide.txt"
    "../knowledge_base/04_Company_Context_and_Team.txt"
    "../knowledge_base/05_Communication_Templates.txt"
)

for file in "${KB_FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✅ $(basename $file)"
    else
        echo "  ❌ Missing: $(basename $file)"
        ERRORS=$((ERRORS + 1))
    fi
done

# Check 7: Python dependencies
echo "✓ Checking Python dependencies..."
if pip list | grep -q "ibm-watsonx-orchestrate"; then
    echo "  ✅ ibm-watsonx-orchestrate installed"
else
    echo "  ⚠️  ibm-watsonx-orchestrate not found in pip"
    echo "     Will be installed during deployment"
fi

echo ""
echo "=================================================="
if [ $ERRORS -eq 0 ]; then
    echo "✅ ALL CHECKS PASSED - Ready for deployment!"
    echo "=================================================="
    echo ""
    echo "Next steps:"
    echo "1. Run: ./import-all.sh"
    echo "2. Test: orchestrate chat start"
    exit 0
else
    echo "❌ FOUND $ERRORS ERROR(S) - Please fix before deployment"
    echo "=================================================="
    exit 1
fi
