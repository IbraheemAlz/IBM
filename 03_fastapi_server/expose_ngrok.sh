#!/bin/bash
# Expose local server via Ngrok

echo "🌐 Exposing server via Ngrok..."
echo ""
echo "Prerequisites:"
echo "1. Install ngrok: https://ngrok.com/download"
echo "2. Sign up for free account: https://dashboard.ngrok.com/signup"
echo "3. Authenticate: ngrok config add-authtoken YOUR_TOKEN"
echo ""

# Check if ngrok is installed
if ! command -v ngrok &> /dev/null; then
    echo "❌ Error: ngrok is not installed"
    echo "Install it with: curl -s https://ngrok-agent.s3.amazonaws.com/ngrok.asc | sudo tee /etc/apt/trusted.gpg.d/ngrok.asc >/dev/null && echo \"deb https://ngrok-agent.s3.amazonaws.com buster main\" | sudo tee /etc/apt/sources.list.d/ngrok.list && sudo apt update && sudo apt install ngrok"
    exit 1
fi

echo "✅ Starting Ngrok tunnel on port 8000..."
echo ""
echo "Your public URL will appear below. Copy it for use in watsonx Orchestrate."
echo ""

# Start ngrok
ngrok http 8000
