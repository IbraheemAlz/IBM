#!/bin/bash
# Remove all AI PMO Agent components from IBM watsonx Orchestrate

set -e

echo "=================================================="
echo "Removing AI PMO Agent from watsonx Orchestrate"
echo "=================================================="
echo ""

# Remove Agent
echo "🗑️  Removing Agent..."
orchestrate agents remove -n ai_pmo_agent || echo "Agent not found or already removed"

# Remove Knowledge Base
echo "🗑️  Removing Knowledge Base..."
orchestrate knowledge-bases remove -n technova_pmo_kb || echo "Knowledge base not found or already removed"

# Remove Tools
echo "🗑️  Removing Tools..."
TOOLS=(
    "list_projects"
    "create_issue"
    "get_issue_details"
    "list_issues"
    "transcribe_audio"
    "read_file_content"
    "fetch_latest_emails"
    "send_email_reply"
    "send_slack_alert"
    "get_slack_user"
    "run_triage_workflow"
    "run_prd_workflow"
    "run_standup_workflow"
    "get_workspace_members"
)

for tool in "${TOOLS[@]}"; do
    orchestrate tools remove -n $tool || echo "Tool $tool not found or already removed"
done

echo ""
echo "✅ Removal Complete!"
