"""
FastAPI Server for IBM watsonx Orchestrate Tools
Exposes existing tool functions as REST API endpoints with Pydantic validation.
"""
import os
import json
from typing import Optional, List, Dict, Any
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Import tool functions (FastAPI compatible versions without @tool decorator)
from tools.plane_tools_fastapi import (
    list_projects,
    create_issue,
    get_issue_details,
    list_issues,
    get_workspace_members
)
from tools.workflow_tools_fastapi import (
    run_triage_workflow,
    run_prd_workflow,
    run_standup_workflow
)
from tools.general_tools_fastapi import read_file_content
from tools.slack_tools_fastapi import send_slack_alert, get_slack_user
from tools.gmail_tools_fastapi import fetch_latest_emails, send_email_reply

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="IBM watsonx Orchestrate Tools API",
    description="Lightweight FastAPI server exposing PMO agent tools for watsonx Orchestrate",
    version="1.0.0",
    docs_url="/docs",
    openapi_url="/openapi.json"
)

# ============================================================================
# PYDANTIC REQUEST MODELS
# ============================================================================

class CreateIssueRequest(BaseModel):
    project_id: str = Field(..., description="The ID of the project where the issue will be created")
    title: str = Field(..., description="The title of the issue")
    description: str = Field(..., description="The HTML description of the issue")
    priority: str = Field(default="None", description="Priority: Urgent, High, Medium, Low, None")

    class Config:
        json_schema_extra = {
            "example": {
                "project_id": "c3e8641d-06ca-4f2c-bad2-213476884978",
                "title": "Login 500 Error",
                "description": "Users cannot login to the dashboard",
                "priority": "High"
            }
        }


# ============================================================================
# PYDANTIC RESPONSE MODELS
# ============================================================================

class ProjectResponse(BaseModel):
    id: str = Field(..., description="Project UUID")
    name: str = Field(..., description="Project name")
    identifier: str = Field(..., description="Project identifier (e.g., 'PROJ')")
    description: Optional[str] = Field(None, description="Project description")

    class Config:
        json_schema_extra = {
            "example": {
                "id": "c3e8641d-06ca-4f2c-bad2-213476884978",
                "name": "TechNova Platform",
                "identifier": "TECH",
                "description": "Main platform development project"
            }
        }


class IssueResponse(BaseModel):
    id: str = Field(..., description="Issue UUID")
    name: str = Field(..., description="Issue title")
    sequence_id: int = Field(..., description="Issue number")
    project: str = Field(..., description="Project UUID")
    state: str = Field(..., description="State UUID")
    priority: Optional[str] = Field(None, description="Priority level")
    assignees: List[str] = Field(default_factory=list, description="List of assignee UUIDs")
    created_at: str = Field(..., description="Creation timestamp")

    class Config:
        json_schema_extra = {
            "example": {
                "id": "abc123-def456-ghi789",
                "name": "Login 500 Error",
                "sequence_id": 42,
                "project": "c3e8641d-06ca-4f2c-bad2-213476884978",
                "state": "state-uuid-123",
                "priority": "high",
                "assignees": ["user-uuid-1", "user-uuid-2"],
                "created_at": "2024-01-15T10:30:00Z"
            }
        }


class WorkspaceMemberResponse(BaseModel):
    id: str = Field(..., description="Member UUID")
    member: str = Field(..., description="User UUID")
    role: int = Field(..., description="Role level")
    created_at: str = Field(..., description="Join timestamp")

    class Config:
        json_schema_extra = {
            "example": {
                "id": "member-uuid-123",
                "member": "user-uuid-456",
                "role": 20,
                "created_at": "2024-01-01T00:00:00Z"
            }
        }


class WorkflowResponse(BaseModel):
    status: str = Field(..., description="Workflow execution status")
    message: str = Field(..., description="Workflow result message")

    class Config:
        json_schema_extra = {
            "example": {
                "status": "completed",
                "message": "Triage workflow completed successfully"
            }
        }


class FileContentResponse(BaseModel):
    content: str = Field(..., description="File content")
    file_path: str = Field(..., description="Path to the file")

    class Config:
        json_schema_extra = {
            "example": {
                "content": "Product Requirements Document...",
                "file_path": "/home/user/documents/prd.txt"
            }
        }


class SlackResponse(BaseModel):
    success: bool = Field(..., description="Operation success status")
    message: str = Field(..., description="Response message")
    data: Optional[Dict[str, Any]] = Field(None, description="Additional response data")

    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Message sent successfully",
                "data": {"channel": "C123456", "timestamp": "1234567890.123456"}
            }
        }


class EmailResponse(BaseModel):
    success: bool = Field(..., description="Operation success status")
    message: str = Field(..., description="Response message")
    count: Optional[int] = Field(None, description="Number of emails processed")

    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "message": "Email sent successfully",
                "count": 1
            }
        }


class ApiResponse(BaseModel):
    success: bool = Field(..., description="Operation success status")
    data: Any = Field(..., description="Response data")

    class Config:
        json_schema_extra = {
            "example": {
                "success": True,
                "data": {"result": "operation completed"}
            }
        }


class GetIssueDetailsRequest(BaseModel):
    project_identifier: str = Field(..., description="The project identifier (e.g., 'PROJ')")
    issue_identifier: str = Field(..., description="The issue number (e.g., '123')")

    class Config:
        json_schema_extra = {
            "example": {
                "project_identifier": "PROJ",
                "issue_identifier": "123"
            }
        }


class ListIssuesRequest(BaseModel):
    project_id: str = Field(..., description="The ID of the project")

    class Config:
        json_schema_extra = {
            "example": {
                "project_id": "c3e8641d-06ca-4f2c-bad2-213476884978"
            }
        }


class ReadFileRequest(BaseModel):
    file_path: str = Field(..., description="The absolute path to the file")

    class Config:
        json_schema_extra = {
            "example": {
                "file_path": "/home/user/documents/prd.txt"
            }
        }


class SendSlackAlertRequest(BaseModel):
    recipient: str = Field(..., description="Slack user, email, or channel (e.g., '#urgent-bugs', '@sarah')")
    message: str = Field(..., description="The message content to send")

    class Config:
        json_schema_extra = {
            "example": {
                "recipient": "@sarah",
                "message": "Urgent: Login issue reported by customer"
            }
        }


class GetSlackUserRequest(BaseModel):
    name_or_email: str = Field(..., description="The name or email of the user to find")

    class Config:
        json_schema_extra = {
            "example": {
                "name_or_email": "sarah"
            }
        }


class FetchEmailsRequest(BaseModel):
    count: int = Field(default=5, ge=1, le=50, description="Number of emails to retrieve (1-50)")

    class Config:
        json_schema_extra = {
            "example": {
                "count": 10
            }
        }


class SendEmailRequest(BaseModel):
    to: str = Field(..., description="Recipient email address")
    subject: str = Field(..., description="Email subject")
    body: str = Field(..., description="Email body content")

    class Config:
        json_schema_extra = {
            "example": {
                "to": "customer@example.com",
                "subject": "Re: Login Issue",
                "body": "Thank you for reporting this issue..."
            }
        }


# ============================================================================
# PLANE.SO ENDPOINTS
# ============================================================================

@app.post(
    "/plane/list-projects",
    summary="List all projects",
    description="Retrieve all projects in the Plane workspace",
    tags=["Plane"],
    response_model=ApiResponse
)
async def api_list_projects():
    """List all projects in the Plane workspace."""
    try:
        result = await list_projects()
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/plane/create-issue",
    summary="Create a new issue",
    description="Create a new issue in a Plane project",
    tags=["Plane"],
    response_model=ApiResponse
)
async def api_create_issue(request: CreateIssueRequest):
    """Create a new issue in a Plane project."""
    try:
        result = await create_issue(
            project_id=request.project_id,
            title=request.title,
            description=request.description,
            priority=request.priority
        )
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/plane/get-issue-details",
    summary="Get issue details",
    description="Get details of a specific issue using its readable identifier (e.g., PROJ-123)",
    tags=["Plane"],
    response_model=ApiResponse
)
async def api_get_issue_details(request: GetIssueDetailsRequest):
    """Get details of a specific issue."""
    try:
        result = await get_issue_details(
            project_identifier=request.project_identifier,
            issue_identifier=request.issue_identifier
        )
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/plane/list-issues",
    summary="List project issues",
    description="List all issues in a specific project",
    tags=["Plane"],
    response_model=ApiResponse
)
async def api_list_issues(request: ListIssuesRequest):
    """List all issues in a specific project."""
    try:
        result = await list_issues(project_id=request.project_id)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/plane/get-workspace-members",
    summary="Get workspace members",
    description="Get all members in the current Plane workspace",
    tags=["Plane"],
    response_model=ApiResponse
)
async def api_get_workspace_members():
    """Get all members in the current Plane workspace."""
    try:
        result = await get_workspace_members()
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# WORKFLOW ENDPOINTS
# ============================================================================

@app.post(
    "/workflow/run-triage",
    summary="Run triage workflow",
    description="Triggers the Email/DM Triage Workflow",
    tags=["Workflows"],
    response_model=ApiResponse
)
async def api_run_triage_workflow():
    """Trigger the Email/DM Triage Workflow."""
    try:
        result = await run_triage_workflow()
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/workflow/run-prd",
    summary="Run PRD workflow",
    description="Triggers the PRD Processing Workflow",
    tags=["Workflows"],
    response_model=ApiResponse
)
async def api_run_prd_workflow():
    """Trigger the PRD Processing Workflow."""
    try:
        result = await run_prd_workflow()
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/workflow/run-standup",
    summary="Run standup workflow",
    description="Triggers the Standup Meeting Workflow",
    tags=["Workflows"],
    response_model=ApiResponse
)
async def api_run_standup_workflow():
    """Trigger the Standup Meeting Workflow."""
    try:
        result = await run_standup_workflow()
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# GENERAL TOOLS ENDPOINTS
# ============================================================================

@app.post(
    "/tools/read-file",
    summary="Read file content",
    description="Read the content of a text file (e.g., PRD, Email, Meeting Notes)",
    tags=["General Tools"],
    response_model=ApiResponse
)
async def api_read_file(request: ReadFileRequest):
    """Read the content of a text file."""
    try:
        result = read_file_content(file_path=request.file_path)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# SLACK ENDPOINTS
# ============================================================================

@app.post(
    "/slack/send-alert",
    summary="Send Slack alert",
    description="Send a Slack message to a user or channel",
    tags=["Slack"],
    response_model=ApiResponse
)
async def api_send_slack_alert(request: SendSlackAlertRequest):
    """Send a Slack message to a user or channel."""
    try:
        result = send_slack_alert(recipient=request.recipient, message=request.message)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/slack/get-user",
    summary="Get Slack user",
    description="Find a Slack user's ID or username by their name or email",
    tags=["Slack"],
    response_model=ApiResponse
)
async def api_get_slack_user(request: GetSlackUserRequest):
    """Find a Slack user's ID or username."""
    try:
        result = get_slack_user(name_or_email=request.name_or_email)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# GMAIL ENDPOINTS
# ============================================================================

@app.post(
    "/gmail/fetch-emails",
    summary="Fetch latest emails",
    description="Fetch the latest emails from Gmail inbox",
    tags=["Gmail"],
    response_model=ApiResponse
)
async def api_fetch_emails(request: FetchEmailsRequest):
    """Fetch the latest emails from Gmail."""
    try:
        result = fetch_latest_emails(count=request.count)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post(
    "/gmail/send-reply",
    summary="Send email reply",
    description="Send an email reply via Gmail",
    tags=["Gmail"],
    response_model=ApiResponse
)
async def api_send_email(request: SendEmailRequest):
    """Send an email reply via Gmail."""
    try:
        result = send_email_reply(to=request.to, subject=request.subject, body=request.body)
        return {"success": True, "data": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============================================================================
# HEALTH CHECK
# ============================================================================

@app.get(
    "/health",
    summary="Health check",
    description="Check if the API is running",
    tags=["System"]
)
async def health_check():
    """Health check endpoint."""
    return JSONResponse(content={
        "status": "healthy",
        "service": "IBM watsonx Orchestrate Tools API",
        "version": "1.0.0"
    })


# ============================================================================
# ROOT ENDPOINT
# ============================================================================

@app.get("/", tags=["System"])
async def root():
    """Root endpoint with API information."""
    return {
        "message": "IBM watsonx Orchestrate Tools API",
        "version": "1.0.0",
        "docs": "/docs",
        "openapi": "/openapi.json"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
