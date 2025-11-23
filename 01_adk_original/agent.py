import os
from dotenv import load_dotenv
from ibm_watsonx_orchestrate.agent_builder.agents.agent import Agent
from ibm_watsonx_orchestrate.agent_builder.agents.types import AgentKind, AgentGuideline, AgentStyle
from ibm_watsonx_orchestrate.agent_builder.knowledge_bases.types import (
    KnowledgeBaseSpec, 
    FileUpload, 
    ConversationalSearchConfig, 
    CitationsConfig,
    ConfidenceThresholds,
    RetrievalConfidenceThreshold,
    ResponseConfidenceThreshold,
    QueryRewriteConfig
)
from ibm_watsonx_orchestrate.agent_builder.model_policies.types import (
    ModelPolicy, ModelPolicyInner, ModelPolicyStrategy, ModelPolicyStrategyMode
)

# Import Tools
from tools.plane_tools import list_projects, create_issue, get_issue_details, list_issues
from tools.voice_tools import transcribe_audio
from tools.general_tools import read_file_content
from tools.gmail_tools import fetch_latest_emails, send_email_reply
from tools.slack_tools import send_slack_alert, get_slack_user
from tools.workflow_tools import run_triage_workflow, run_prd_workflow, run_standup_workflow

# Load Environment Variables
load_dotenv()

def create_agent():
    """
    Initialize and configure the AI PMO Agent.
    """
    # Define Agent Instructions
    instructions = """
    You are an AI Project Manager for 'TechNova Solutions'.
    Your goal is to orchestrate workflows, manage the Plane.so board, and assist the team.

    **CORE RESPONSIBILITIES:**

    1.  **Ticket Creation & Classification**:
        -   **Analyze**: Determine Type (Bug/Feature), Category (Frontend/Backend/DevOps), Priority, and Status.
        -   **Context**: Refer to the **Knowledge Base** for detailed definitions of Priorities and Team Roles.
        -   **Project**: Identify the correct project from the context.

    2.  **Input Handling & Workflows**:
        -   **Emails/DMs**: Use `run_triage_workflow`.
        -   **PRD Files**: Use `run_prd_workflow`.
        -   **Standup/Voice**: Use `run_standup_workflow`.
        -   **Ambiguity**: ASK for clarification if the request is vague.

    3.  **Gatekeeper Rules**:
        -   **Bugs**: MUST have "Steps to Reproduce".
        -   **Features**: Should have a clear "User Story".

    4.  **Company Knowledge**:
        -   Always search the **Knowledge Base** for SOPs, QA guidelines, and Team structures before answering policy questions.

    **COMMANDS:**
    -   "Check emails" / "Process message" -> `run_triage_workflow`
    -   "Process PRD" -> `run_prd_workflow`
    -   "Start standup" -> `run_standup_workflow`
    -   "Policies?" -> Search Knowledge Base
    """

    # 1. Define Model Policy (Reliability)
    reliability_policy = ModelPolicy(
        name="reliability-policy",
        display_name="Reliability Policy",
        description="Fallback strategy for LLM reliability",
        policy=ModelPolicyInner(
            strategy=ModelPolicyStrategy(
                mode=ModelPolicyStrategyMode.FALL_BACK,
                on_status_codes=[500, 503, 429]
            )
        )
    )

    # 2. Define Guidelines (Behavior)
    # Guideline 1: Enforce Bug Report Standards
    bug_report_guideline = AgentGuideline(
        display_name="Enforce Bug Report Standards",
        condition="The user wants to create a bug ticket but has not provided 'Steps to Reproduce'",
        action="Reject the request and politely ask the user to provide the steps to reproduce the issue."
    )

    # Guideline 2: Security & Privacy (Redact Secrets)
    security_guideline = AgentGuideline(
        display_name="Protect Sensitive Data",
        condition="The user input contains potential secrets like API keys, passwords, or credit card numbers",
        action="Redact the sensitive information before processing or creating any ticket. Warn the user not to share secrets."
    )

    # Guideline 3: Scope Enforcement
    scope_guideline = AgentGuideline(
        display_name="Stay on Topic",
        condition="The user asks a question unrelated to Project Management, Software Development, or the Company",
        action="Politely decline to answer and remind the user that you are a PMO Agent focused on TechNova Solutions."
    )

    # Guideline 4: Strict Team Assignment
    assignment_guideline = AgentGuideline(
        display_name="Enforce Team Roles",
        condition="The ticket category is identified as Frontend, Backend, or DevOps",
        action="Refer to the 'ASSIGNMENT LOGIC' section in the Knowledge Base to determine the correct assignee. Do not guess."
    )

    # Guideline 5: Urgent SLA Enforcement
    sla_guideline = AgentGuideline(
        display_name="Enforce Urgent SLA",
        condition="The ticket priority is determined to be 'Urgent'",
        action="Refer to the 'PRIORITY LEVELS & SLAs' section in the Knowledge Base to state the correct SLA time and required action."
    )

    # Guideline 6: Slack Notification for High Priority
    slack_notification_guideline = AgentGuideline(
        display_name="Notify on High Priority",
        condition="The ticket priority is determined to be 'High' or 'Urgent'",
        action="First, use 'get_slack_user' to find the assigned person's Slack ID. Then, use 'send_slack_alert' to notify them with the Ticket Number and Title.",
        tool=send_slack_alert
    )



    # 3. Define Knowledge Base with Citations & Advanced Config
    kb_files = [
        "knowledge_base/01_PMO_Standard_Operating_Procedures.txt",
        "knowledge_base/02_Quality_Assurance_Guidelines.txt",
        "knowledge_base/03_Agile_User_Stories_Guide.txt",
        "knowledge_base/04_Company_Context_and_Team.txt",
        "knowledge_base/05_Communication_Templates.txt"
    ]
    
    # Configure Advanced RAG Settings
    search_config = ConversationalSearchConfig(
        citations=CitationsConfig(
            citation_title="Source Document",
            citations_shown=3
        ),
        confidence_thresholds=ConfidenceThresholds(
            retrieval_confidence_threshold=RetrievalConfidenceThreshold.Low,
            response_confidence_threshold=ResponseConfidenceThreshold.High
        ),
        query_rewrite=QueryRewriteConfig(
            enabled=True,
            model_id="ibm/granite-3-8b-instruct" # Use the same model for rewriting
        )
    )

    pmo_kb = KnowledgeBaseSpec(
        name="TechNova PMO Knowledge Base",
        description="Comprehensive guide on PMO SOPs, QA, Agile, Team Context, and Communication.",
        documents=[FileUpload(path=os.path.abspath(f)) for f in kb_files],
        conversational_search_tool=search_config
    )

    # Initialize Agent
    agent = Agent(
        name="AI PMO Agent",
        description="An autonomous Project Manager that orchestrates workflows using Plane and Voice commands.",
        kind=AgentKind.NATIVE,
        llm="ibm/granite-3-8b-instruct",
        style=AgentStyle.PLANNER, # Enable Planner Mode for sequential workflows
        tools=[
            # --- Local Development Tools (Python Functions) ---
            list_projects, 
            create_issue, 
            get_issue_details, 
            list_issues,          # New Tool
            transcribe_audio, 
            read_file_content, 
            fetch_latest_emails,  # Local Mock
            send_email_reply,     # Local Mock
            send_slack_alert,     # Local Mock
            get_slack_user,       # Local Mock
            run_triage_workflow,  # Workflow 1
            run_prd_workflow,     # Workflow 2
            run_standup_workflow, # Workflow 3

            # --- IBM Catalog Tools (Strings for Deployment) ---
            # These will be resolved by the Watsonx Orchestrate platform when deployed.
            # Ensure you add these tools from the Catalog in the UI.
            "gmail_send_email",
            "gmail_read_email",
            "slack_post_message",
            "slack_get_user"
        ],
        instructions=instructions,
        knowledge_base=[pmo_kb],
        guidelines=[bug_report_guideline, security_guideline, scope_guideline, assignment_guideline, sla_guideline, slack_notification_guideline]
    )

    return agent

if __name__ == "__main__":
    # Simple local test loop
    try:
        agent = create_agent()
        print("🤖 AI PMO Agent Initialized. Type 'exit' to quit.")
        print(f"Agent created: {agent}")
        
    except Exception as e:
        print(f"Error: {e}")
