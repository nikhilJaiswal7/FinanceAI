# AI Personal Finance Agent

A production-grade, AI-powered personal finance management system built with modern web technologies and advanced machine learning (LangGraph multi-agent architecture).

## 🚀 Project Overview

The AI Finance Agent helps users manage finances through automated categorization, anomaly detection, spending prediction, and conversational AI assistance.

### Key Technologies
- **Backend**: FastAPI 0.136+, SQLAlchemy 2.0, Pydantic v2, Redis, ChromaDB.
- **AI/ML**: LangGraph (Multi-agent StateGraph orchestration), LangChain 0.3+, Google Gemini / OpenAI.
- **Frontend**: Next.js 15 (App Router), React 19, TypeScript, TailwindCSS, Zustand, Recharts, Shadcn UI.
- **Infrastructure**: Docker & Docker Compose.

### Core Architecture (Upgraded)
- **Multi-Agent System**: Orchestrated by **LangGraph StateGraph**, featuring:
  - **Planner Agent**: Dynamic routing based on intent.
  - **Budget Agent**: Analyzes category limits and status.
  - **Prediction Agent**: Forecasts future spending patterns.
  - **Fraud Detection Agent**: Identifies anomalies and suspicious transactions.
  - **Subscription Manager**: Detects and tracks recurring costs.
  - **Financial Advisor**: General conversational advice.
- **Unified Context**: Agents receive a comprehensive financial snapshot (budgets, trends, recent tx) via a centralized context provider.

---

## 🛠️ Building and Running

### Prerequisites
- Python 3.12+
- Node.js 22+
- Google Gemini API Key (set in `backend/.env`)

### Quick Start (Recommended)
We provide a unified execution script to handle setup, seeding, and execution:
1. Ensure your `.env` files are configured.
2. Run: `python run.py`
3. Access:
   - Frontend: `http://localhost:4000`
   - Backend API Docs: `http://localhost:8000/docs`

### Manual Development Setup

#### Backend
1. Navigate to `backend/`
2. Create venv: `python -m venv venv`
3. Activate venv: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Unix)
4. Install: `pip install -r requirements.txt`
5. Seed Data: `python seed.py`
6. Run: `python -m uvicorn app.main:app --reload --port 8000`

#### Frontend
1. Navigate to `frontend/`
2. Install: `npm install`
3. Run: `npm run dev` (Runs on port 4000)

---

## 🧪 Testing and Validation

### Backend
- **Framework**: `pytest`.
- **Validation**: Use Swagger UI at `/docs`.
- **AI Graph**: Inspect agent routing in `backend/app/agents/graph.py`.

### Frontend
- **Framework**: `jest` & `React Testing Library`.
- **Run Tests**: `npm test`
- **Linting**: `npm run lint`

---

## 📜 Development Conventions

### Backend
- **State Management**: Use `AgentState` in `app/agents/agents.py` for cross-agent communication.
- **Graph Updates**: Modify `app/agents/graph.py` to add new agent nodes or conditional edges.
- **Database**: Use SQLAlchemy 2.0+ ORM; keep business logic in `services/`.

### Frontend
- **Style**: TailwindCSS, Lucide for icons.
- **React**: Use Next.js 15 App Router conventions.
- **API**: Centralized client in `src/lib/api-client.ts`.

### Project Structure
- `backend/app/agents/`: LangGraph orchestration and agent definitions.
- `backend/app/api/v1/endpoints/`: API route handlers.
- `frontend/src/app/`: Next.js 15 App Router pages.
- `run.py`: Unified setup and start script.
