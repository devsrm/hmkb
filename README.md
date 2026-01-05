# HMKB Prototype (Multi-Agent)

This repository contains a **prototype multi-agent system** for capturing
hand gestures using a camera, extracting features, and preparing the data
for storage, matching, and orchestration.

The design follows a **modular agent-based approach**, where each Python
script acts as a **specialized AI agent**, orchestrated later using tools
like n8n.

---

## 🧠 Architecture Overview

Camera
↓
Gesture Capture Agent (MediaPipe)
↓
Feature Extraction Agent
↓
[ Future ]
→ SQL Metadata Store
→ Gesture Matching Agent
→ Frontend / API


Each agent:
- Has a single responsibility
- Communicates via JSON (stdin/stdout)
- Can be orchestrated using n8n or APIs

---

## 📁 Project Structure

hmkb-prototype/
│
├── agents/
│ ├── capture/
│ │ └── capture_gesture.py
│ │
│ ├── features/
│ │ └── extract_features.py
│ │
├── scripts/
│ └── test_camera.py
│
├── venv/
├── requirements.txt
├── .gitignore
└── README.md


---

## 🛠️ Setup Instructions

### 1️⃣ Create and activate virtual environment

```bash
python -m venv venv
venv\Scripts\activate

2️⃣ Install dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

▶️ Running the Agents
✅ Test camera access
python scripts/test_camera.py


You should see a webcam window. Press Q to exit.

✅ Gesture Capture (Visual Debug Mode)

Shows webcam with green hand landmarks.

python agents\capture\capture_gesture.py --visual

Capture → Feature Extraction Pipeline
python agents\capture\capture_gesture.py | python agents\features\extract_features.py

Expected output:

Fixed-size numeric embedding

Confidence score

Frame count

🔑 Design Principles

stdout is data only (JSON)

stderr is logs only

No UI in pipeline mode

Deterministic, replaceable agents

Prototype-first, scale later

🚀 Planned Next Steps

Store embeddings in PostgreSQL

Gesture similarity matching

n8n orchestration

Full-body motion support

Sign language semantics

🧪 Notes

MediaPipe logs are suppressed to avoid breaking pipelines

Visual mode is for human debugging only

Virtual environment (venv/) is intentionally excluded from Git