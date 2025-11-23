import sys
import os
import asyncio
from dotenv import load_dotenv

# Add root directory to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv

print("Importing plane_tools...")
from tools.plane_tools import list_projects
print("Importing workflow_tools...")
from workflows.core import build_triage_flow, build_prd_flow, build_standup_flow
print("Importing agent...")
# from agent import create_agent
from tools.voice_tools import transcribe_audio
print("Imported voice_tools")
from tools.general_tools import read_file_content
print("Imported general_tools")
from tools.gmail_tools import fetch_latest_emails
print("Imported gmail_tools")
from tools.slack_tools import send_slack_alert
print("Imported slack_tools")
from agent import create_agent

load_dotenv()

async def test_plane_connection():
    print("\n--- Testing Plane Connection ---")
    try:
        print("Calling list_projects...")
        result = await list_projects()
        print(f"✅ Projects: {result}")
    except Exception as e:
        print(f"❌ Error calling list_projects: {e}")

def test_workflow_imports():
    print("\n--- Testing Workflow Imports ---")
    try:
        triage = build_triage_flow()
        prd = build_prd_flow()
        standup = build_standup_flow()
        print(f"✅ Workflows imported and built: {triage.name}, {prd.name}, {standup.name}")
    except Exception as e:
        print(f"❌ Error building workflows: {e}")

def test_agent_initialization():
    print("\n--- Testing Agent Initialization ---")
    try:
        agent = create_agent()
        print("✅ Agent initialized successfully.")
        return agent
    except Exception as e:
        print(f"❌ Agent initialization failed: {e}")
        return None

def run_agent_test(agent):
    if not agent:
        return
    
    print("\n--- Testing Agent Tool Registration ---")
    try:
        print(f"Agent Name: {agent.name}")
        # Check if workflow tools are present
        tool_names = [t if isinstance(t, str) else t.name for t in agent.tools]
        print(f"Tools: {tool_names}")
        
        required_tools = ["run_triage_workflow", "run_prd_workflow", "run_standup_workflow"]
        missing = [t for t in required_tools if t not in tool_names]
        
        if not missing:
            print("✅ All workflow tools registered.")
        else:
            print(f"❌ Missing tools: {missing}")
            
    except Exception as e:
        print(f"❌ Agent verification failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_plane_connection())
    test_workflow_imports()
    agent = test_agent_initialization()
    if agent:
        run_agent_test(agent)
