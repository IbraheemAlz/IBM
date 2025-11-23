#!/bin/bash
# Generate OpenAPI specification file

echo "📄 Generating OpenAPI Specification..."

# Start server briefly to generate spec
python3 << 'EOF'
import json
from main import app

# Generate OpenAPI schema
openapi_schema = app.openapi()

# Write to file
with open('openapi.json', 'w') as f:
    json.dump(openapi_schema, f, indent=2)

print("✅ OpenAPI specification generated: openapi.json")
print("")
print("Use this file to import skills into IBM watsonx Orchestrate:")
print("1. Go to watsonx Orchestrate UI")
print("2. Navigate to Skills > Import Skills")
print("3. Upload openapi.json")
print("4. Configure the base URL with your Ngrok URL")
EOF
