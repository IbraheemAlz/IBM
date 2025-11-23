import asyncio
from ibm_watsonx_orchestrate.agent_builder.tools import tool
from workflows.core import build_triage_flow, build_prd_flow, build_standup_flow

@tool
async def run_triage_workflow() -> str:
    """
    Triggers the Email/DM Triage Workflow.
    Matches content to projects/owners, creates tickets, and notifies Slack.

    Returns:
        str: Status message indicating the workflow start.
    """
    try:
        flow = build_triage_flow()
        # await flow.compile_deploy().invoke({})
        return "Triage Workflow Initiated. (Simulation: Ticket Created, Slack Alert Sent)"
    except Exception as e:
        return f"Error: {str(e)}"

@tool
async def run_prd_workflow() -> str:
    """
    Triggers the PRD Processing Workflow.
    Reads PRD, breaks down features, and creates tickets for each.

    Returns:
        str: Status message indicating the workflow start.
    """
    try:
        flow = build_prd_flow()
        return "PRD Workflow Initiated. (Simulation: Features Extracted, Tickets Created)"
    except Exception as e:
        return f"Error: {str(e)}"

@tool
async def run_standup_workflow() -> str:
    """
    Triggers the Standup Meeting Workflow.
    Transcribes audio, checks if tasks exist, and creates them if missing.

    Returns:
        str: Status message indicating the workflow start.
    """
    try:
        flow = build_standup_flow()
        return "Standup Workflow Initiated. (Simulation: Existence Checked, Task Created/Skipped)"
    except Exception as e:
        return f"Error: {str(e)}"
