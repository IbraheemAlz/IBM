# IBM watsonx Orchestrate - Three Approaches

## 🚀 Quick Setup (All at Once)

```bash
# Create and activate venv
python3 -m venv venv
source venv/bin/activate

# Install all dependencies
./setup_all.sh
```

---

## 📁 Choose Your Approach

### 1️⃣ ADK Original
```bash
source venv/bin/activate
cd 01_adk_original
python agent.py
```
Traditional IBM ADK with `@tool` decorators

### 2️⃣ Docker Setup  
```bash
cd 02_docker_setup/deployment
./setup-hackathon.sh
```
Production containerized deployment

### 3️⃣ FastAPI Server ⭐ RECOMMENDED
```bash
source venv/bin/activate
cd 03_fastapi_server
./run_server.sh
```
Lightweight REST API (no Docker, low resources)

---

## 📦 Structure

```
IBM/
├── venv/                    # Shared virtual environment
├── .env                     # Shared environment variables (ALL approaches)
├── .gitignore               # Git ignore file
├── requirements.txt         # All dependencies (ALL approaches)
├── setup_all.sh             # Install all dependencies
├── 01_adk_original/         # ADK approach
├── 02_docker_setup/         # Docker approach
└── 03_fastapi_server/       # FastAPI approach
```

Each folder contains its own:
- `knowledge_base/` (PMO KB)
- `scripts/` & `workflows/`
- `README.md` (specific instructions)

**Shared across all approaches:**
- `venv/` - One virtual environment
- `.env` - One configuration file
- `requirements.txt` - One dependency file

---

**The shared `venv/` works for all three approaches!**
