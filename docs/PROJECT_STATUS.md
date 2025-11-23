# Project Status: AI PMO Agent

## Overview
We have successfully built and verified an **AI Project Manager Agent** using **IBM watsonx Orchestrate (ADK)** and **Plane MCP**. The agent is capable of managing projects, creating tickets, and processing voice commands.

## Current State
- **Agent Logic**: Implemented in `agent.py`.
- **Tools**:
    - `tools/plane_tools.py`: Connects to Plane.so via MCP.
    - `tools/voice_tools.py`: Transcribes audio using Watson Speech-to-Text.
- **Infrastructure**:
    - **Plane**: Hosted instance (`plane.logatta.com`).
    - **Runtime**: Local Python script (`agent.py`).
    - **Docker**: **Not required** for the current workflow (Python-only).

## Environment Variables
The following variables in `.env` are required for the Python agent:
- `PLANE_API_KEY`, `PLANE_API_HOST_URL`, `PLANE_WORKSPACE_SLUG` (for Plane)
- `IBM_CLOUD_API_KEY`, `WATSONX_PROJECT_ID`, `WATSONX_URL` (for IBM Granite)
- `STT_API_KEY`, `STT_URL` (for Watson Speech-to-Text)

> **Note**: `WATSONX_APIKEY` and `WATSONX_SPACE_ID` are only needed if running the full `orchestrate server` with Docker, which we are skipping.

## How to Run
1.  Activate virtual environment: `source venv/bin/activate`
2.  Run the agent: `python agent.py`

## Verification
Run `python verify_setup.py` to confirm connectivity and tool registration.
