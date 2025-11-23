import asyncio
import os
from dotenv import load_dotenv
from ibm_watsonx_orchestrate.agent_builder.agents.agent import Agent
from ibm_watsonx_orchestrate.agent_builder.agents.types import AgentKind


# Import Tools
from tools.plane_tools import list_projects, create_issue, get_issue_details
from tools.voice_tools import transcribe_audio
from tools.general_tools import read_file_content
from agent import create_agent

# Load Environment Variables
load_dotenv()

async def main():
    agent = create_agent()
    print("🤖 AI PMO Agent Ready! (Type 'exit' to quit)")
    print("You can ask: 'Create a ticket', 'Read this PRD', 'Company Info', or provide an audio file.")

    # Note: The ADK 'Agent' class is a specification. To run it, we typically need a runtime or runner.
    # Since we don't have the full 'orchestrate server', we might need to use a local runner if available in the SDK.
    # Let's check if we can use the tools and LLM directly or if there's a 'Runner' class.
    # Based on previous exploration, 'Agent' is a Pydantic model.
    # The actual execution logic (ReAct loop) is what we need.
    # If the SDK doesn't provide a standalone local runner for the 'Agent' spec, we might need to implement a simple loop
    # using the LLM and tools directly, effectively "simulating" the agent for this Python-only mode.
    
    # For now, let's create a simple loop that uses the tools directly if the user asks, 
    # or just acknowledge that we are in "Headless Mode" where the agent logic is defined but needs a runner.
    
    # HOWEVER, to give the user a working "Yes", let's try to use LangChain/LangGraph if it was installed, 
    # but we removed it.
    # The IBM ADK 'Agent' is designed to run on the Orchestrate platform.
    # Without the server, we are limited.
    
    # WAIT! The user wants to know if the *Agent* will write it correctly.
    # The answer is YES, the *logic* is there.
    # But to *demonstrate* it, we need to run it.
    
    print("\n⚠️  NOTE: You are running in Python-only mode.")
    print("To fully execute the agent loop (Reasoning -> Tool Call), we typically use the Orchestrate Server.")
    print("However, I can demonstrate the *Tools* are ready.")
    
    try:
        while True:
            user_input = input("\nUser: ").strip()
            if user_input.lower() in ["exit", "quit"]:
                print("👋 Exiting. Goodbye!")
                break
                
            # Simple keyword matching for demonstration since we don't have the full ReAct engine running locally without Docker
            if "list projects" in user_input.lower():
                print("🤖 Agent: checking Plane...")
                result = await list_projects()
                print(f"Agent: Here are your projects:\n{result}")
            elif "create" in user_input.lower() and "ticket" in user_input.lower():
                 print("🤖 Agent: I can create a ticket. Please provide Project ID, Title, and Description.")
                 # This is a mock interaction because the full LLM loop isn't active in this script.
            else:
                print("🤖 Agent: I heard you, but I need the Orchestrate Server to fully 'think'.")
                print("For now, try 'list projects'.")
    except KeyboardInterrupt:
        print("\n👋 Exiting. Goodbye!")

if __name__ == "__main__":
    asyncio.run(main())
