# AI PMO Agent Walkthrough

The **AI PMO Agent** is now set up and ready to use. It connects to your hosted Plane instance and uses IBM Granite to manage your projects.

## Prerequisites

- Python 3.12+
- Virtual environment set up (`venv`)
- `.env` file configured with Plane and IBM credentials

## Running the Agent

To start the agent in interactive mode:

```bash
source venv/bin/activate
python agent.py
```

## Capabilities

1.  **List Projects**: Ask "List all projects" to see your Plane projects.
2.  **Create Issues**: Ask "Create a bug report for X" (ensure you provide steps to reproduce!).
3.  **Voice Commands**: The agent can process audio files (requires `transcribe_audio` tool usage).

## Verification

You can verify the setup at any time by running:

```bash
source venv/bin/activate
python verify_setup.py
```

This script checks:
- Connection to Plane MCP Server (lists projects).
- Initialization of the IBM watsonx Agent.
