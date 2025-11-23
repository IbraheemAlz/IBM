#!/bin/bash
# Test all API endpoints locally

BASE_URL="http://localhost:8000"

echo "🧪 Testing FastAPI Endpoints"
echo "============================="
echo ""

# Test health check
echo "1️⃣ Health Check"
echo "GET $BASE_URL/health"
curl -s "$BASE_URL/health" | jq .
echo ""
echo ""

# Test root
echo "2️⃣ Root Endpoint"
echo "GET $BASE_URL/"
curl -s "$BASE_URL/" | jq .
echo ""
echo ""

# Test list projects
echo "3️⃣ List Projects"
echo "POST $BASE_URL/plane/list-projects"
curl -s -X POST "$BASE_URL/plane/list-projects" | jq .
echo ""
echo ""

# Test get workspace members
echo "4️⃣ Get Workspace Members"
echo "POST $BASE_URL/plane/get-workspace-members"
curl -s -X POST "$BASE_URL/plane/get-workspace-members" | jq .
echo ""
echo ""

# Test create issue
echo "5️⃣ Create Issue"
echo "POST $BASE_URL/plane/create-issue"
curl -s -X POST "$BASE_URL/plane/create-issue" \
  -H "Content-Type: application/json" \
  -d '{
    "project_id": "test-project-123",
    "title": "Test Issue from FastAPI",
    "description": "This is a test issue created via FastAPI",
    "priority": "High"
  }' | jq .
echo ""
echo ""

# Test run triage workflow
echo "6️⃣ Run Triage Workflow"
echo "POST $BASE_URL/workflow/run-triage"
curl -s -X POST "$BASE_URL/workflow/run-triage" | jq .
echo ""
echo ""

# Test run PRD workflow
echo "7️⃣ Run PRD Workflow"
echo "POST $BASE_URL/workflow/run-prd"
curl -s -X POST "$BASE_URL/workflow/run-prd" | jq .
echo ""
echo ""

# Test run standup workflow
echo "8️⃣ Run Standup Workflow"
echo "POST $BASE_URL/workflow/run-standup"
curl -s -X POST "$BASE_URL/workflow/run-standup" | jq .
echo ""
echo ""

# Test send Slack alert
echo "9️⃣ Send Slack Alert"
echo "POST $BASE_URL/slack/send-alert"
curl -s -X POST "$BASE_URL/slack/send-alert" \
  -H "Content-Type: application/json" \
  -d '{
    "recipient": "@sarah",
    "message": "Test alert from FastAPI"
  }' | jq .
echo ""
echo ""

# Test get Slack user
echo "🔟 Get Slack User"
echo "POST $BASE_URL/slack/get-user"
curl -s -X POST "$BASE_URL/slack/get-user" \
  -H "Content-Type: application/json" \
  -d '{
    "name_or_email": "sarah"
  }' | jq .
echo ""
echo ""

# Test fetch emails
echo "1️⃣1️⃣ Fetch Emails"
echo "POST $BASE_URL/gmail/fetch-emails"
curl -s -X POST "$BASE_URL/gmail/fetch-emails" \
  -H "Content-Type: application/json" \
  -d '{
    "count": 5
  }' | jq .
echo ""
echo ""

echo "✅ All tests completed!"
echo ""
echo "📖 View interactive docs at: $BASE_URL/docs"
echo "📄 View OpenAPI spec at: $BASE_URL/openapi.json"
