"""
Plane.so Integration Tools for IBM watsonx Orchestrate
These tools connect to Plane.so via the MCP server for project management.
"""
import os
from typing import Optional
from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from ibm_watsonx_orchestrate.agent_builder.tools import tool

load_dotenv()

# Plane MCP Configuration
server_params = StdioServerParameters(
    command="npx",
    args=["-y", "@makeplane/plane-mcp-server"],
    env={
        "PLANE_API_KEY": os.getenv("PLANE_API_KEY"),
        "PLANE_API_HOST_URL": os.getenv("PLANE_API_HOST_URL"),
        "PLANE_WORKSPACE_SLUG": os.getenv("PLANE_WORKSPACE_SLUG"),
        **os.environ
    }
)

@tool
async def list_projects():
    """
    List all projects in the Plane workspace.
    
    Returns:
        str: A formatted list of projects or an error message.
    """
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                result = await session.call_tool("get_projects", {})
                return result.content[0].text
    except Exception as e:
        return f"Error listing projects: {str(e)}"

@tool
async def create_issue(project_id: str, title: str, description: str, priority: str = "None"):
    """
    Create a new issue in a Plane project.
    
    Args:
        project_id (str): The ID of the project where the issue will be created.
        title (str): The title of the issue.
        description (str): The HTML description of the issue.
        priority (str): The priority of the issue (e.g., "Urgent", "High", "Medium", "Low", "None"). Default is "None".
    
    Returns:
        str: Success message with issue details or error message.
    """
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                
                issue_data = {
                    "name": title,
                    "description_html": f"<p>{description}</p>",
                }
                
                result = await session.call_tool("create_issue", {
                    "project_id": project_id,
                    "issue_data": issue_data
                })
                return result.content[0].text
    except Exception as e:
        return f"Error creating issue: {str(e)}"

@tool
async def get_issue_details(project_identifier: str, issue_identifier: str):
    """
    Get details of a specific issue using its readable identifier (e.g. PROJ-123).
    
    Args:
        project_identifier (str): The project identifier (e.g. 'PROJ').
        issue_identifier (str): The issue number (e.g. '123').
    
    Returns:
        str: Issue details or error message.
    """
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                result = await session.call_tool("get_issue_using_readable_identifier", {
                    "project_identifier": project_identifier,
                    "issue_identifier": issue_identifier
                }) 
                return result.content[0].text
    except Exception as e:
        return f"Error getting issue details: {str(e)}"

@tool
async def list_issues(project_id: str) -> str:
    """
    List all issues in a specific project.
    
    Args:
        project_id (str): The ID of the project.
    
    Returns:
        str: List of issues or error message.
    """
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                result = await session.call_tool("list_project_issues", {"project_id": project_id})
                return result.content[0].text
    except Exception as e:
        return f"Error listing issues: {str(e)}"

@tool
async def get_workspace_members():
    """
    Get all members in the current Plane workspace.
    
    Returns:
        str: A list of workspace members.
    """
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                result = await session.call_tool("get_workspace_members", {})
                return result.content[0].text
    except Exception as e:
        return f"Error getting workspace members: {str(e)}"
