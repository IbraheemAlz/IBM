"""
Slack Integration Tools for IBM watsonx Orchestrate
Provides Slack messaging and user lookup capabilities for team notifications.
"""
import os
from ibm_watsonx_orchestrate.agent_builder.tools import tool

@tool
def send_slack_alert(recipient: str, message: str) -> str:
    """
    Send a Slack message to a user or channel.
    Useful for notifying the team about Urgent or High priority tickets.
    
    Args:
        recipient (str): The name, email, or channel (e.g., "#urgent-bugs", "@sarah") to send to.
        message (str): The content of the message.
    
    Returns:
        str: Confirmation message or error.
    """
    try:
        # Mock implementation for demonstration
        if os.getenv("SLACK_MOCK_MODE", "true").lower() == "true":
            print(f"\n[MOCK SLACK] Sending to {recipient}: {message}\n")
            return f"✅ Slack message sent to {recipient} successfully."
            
        # Real implementation placeholder
        # from slack_sdk import WebClient
        # client = WebClient(token=os.environ['SLACK_BOT_TOKEN'])
        # response = client.chat_postMessage(channel=recipient, text=message)
        # return f"Message sent: {response['ts']}"
        
        return "Error: Slack token not found. Please set SLACK_BOT_TOKEN."
        
    except Exception as e:
        return f"Error sending Slack message: {str(e)}"

@tool
def get_slack_user(name_or_email: str) -> str:
    """
    Find a Slack user's ID or username by their name or email.
    Use this BEFORE sending a Slack message to ensure you have the correct recipient.
    
    Args:
        name_or_email (str): The name (e.g., "Sarah") or email of the user to find.
    
    Returns:
        str: The Slack user ID or username, or an error message.
    """
    # Mock Database of Users
    mock_users = {
        "sarah": "@sarah_jones",
        "marcus": "@marcus_dev",
        "alex": "@alex_ops",
        "frontend": "@sarah_jones",
        "backend": "@marcus_dev",
        "devops": "@alex_ops"
    }
    
    key = name_or_email.lower().strip()
    if key in mock_users:
        return mock_users[key]
    
    return f"User '{name_or_email}' not found in Slack directory."
