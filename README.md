# AI Personal Finance Agent

A production-grade, AI-powered personal finance management system built with modern web technologies and advanced machine learning.

## 🎯 Features

### Core Functionality
- **User Authentication**: Secure JWT-based authentication system
- **Transaction Management**: Add, categorize, and analyze financial transactions
- **Budget Planning**: Create and manage budgets with real-time tracking
- **Financial Analytics**: Detailed spending insights and trends
- **AI-Powered Analysis**: Intelligent transaction categorization and analysis

### AI Features
- **Smart Categorization**: Automatic expense categorization using LangGraph
- **Anomaly Detection**: Identify unusual transactions and potential fraud
- **Spending Prediction**: Forecast future spending patterns
- **Subscription Detection**: Find and track recurring subscriptions
- **Financial Advisor**: Conversational AI assistant for financial questions
- **Financial Memory**: Persistent learning about user preferences and patterns

### Advanced Capabilities
- **Multi-Agent Architecture**: Router, Budget, Prediction, Fraud Detection, and Advisor agents
- **Conversational Interface**: Chat with your AI financial advisor
- **Real-time Alerts**: Budget notifications and fraud warnings
- **Dark Mode Support**: Full dark mode UI implementation
- **Responsive Design**: Mobile-first, responsive design

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (Next.js 15)                     │
│              React + TailwindCSS + TypeScript                │
└──────────────────────────────────────────────────────────────┘
                              ↕
┌──────────────────────────────────────────────────────────────┐
│                    API Gateway (FastAPI)                      │
│                  REST API with JWT Auth                       │
└──────────────────────────────────────────────────────────────┘
                              ↕
┌──────────────────────────────────────────────────────────────┐
│                  Multi-Agent System (LangGraph)               │
│  ┌─────────────────────────────────────────────────────────┐ │
│  │ • Planner/Router Agent                                  │ │
│  │ • Budget Agent                                          │ │
│  │ • Prediction Agent                                      │ │
│  │ • Fraud Detection Agent                                 │ │
│  │ • Subscription Manager                                  │ │
│  │ • Financial Advisor                                     │ │
│  └─────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────┘
                              ↕
┌──────────────────────────────────────────────────────────────┐
│                    Data & Services Layer                      │
│  ┌──────────────┐  ┌─────────────┐  ┌──────────────────┐     │
│  │  PostgreSQL  │  │    Redis    │  │   ChromaDB       │     │
│  │  (Primary    │  │  (Cache &   │  │  (Vector        │     │
│  │   DB)        │  │   Sessions) │  │   Memory)        │     │
│  └──────────────┘  └─────────────┘  └──────────────────┘     │
└──────────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- Node.js 20+
- PostgreSQL 16
- Redis 7
- OpenAI API Key

### Local Development

1. **Clone the repository**
```bash
git clone <repo-url>
cd ai-finance-agent
```

2. **Set up environment variables**
```bash
cp docker/.env.example docker/.env
# Edit docker/.env with your configuration
```

3. **Start services with Docker Compose**
```bash
docker-compose -f docker/docker-compose.yml up -d
```

4. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Development Setup

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your configuration
python -m uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

## 📁 Project Structure

```
ai-finance-agent/
├── backend/
│   ├── app/
│   │   ├── api/v1/
│   │   │   ├── endpoints/
│   │   │   │   ├── auth.py          # Authentication endpoints
│   │   │   │   ├── transactions.py  # Transaction CRUD
│   │   │   │   ├── budgets.py       # Budget management
│   │   │   │   └── chat.py          # AI chat endpoints
│   │   │   └── api.py               # API router
│   │   ├── agents/
│   │   │   ├── agents.py            # LangGraph agent definitions
│   │   │   └── workflow.py          # Workflow orchestration
│   │   ├── core/
│   │   │   ├── config.py            # Configuration management
│   │   │   └── security.py          # JWT & password handling
│   │   ├── db/
│   │   │   └── database.py          # Database setup
│   │   ├── models/
│   │   │   └── models.py            # SQLAlchemy models
│   │   ├── schemas/
│   │   │   └── schemas.py           # Pydantic schemas
│   │   ├── services/
│   │   │   └── service.py           # Business logic
│   │   ├── tools/
│   │   │   └── finance_tools.py     # LangGraph tools
│   │   ├── utils/
│   │   │   ├── analytics.py         # Analytics functions
│   │   │   └── cache.py             # Redis cache
│   │   └── main.py                  # FastAPI application
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # Environment template
│   └── README.md                    # Backend documentation
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── dashboard/page.tsx   # Dashboard page
│   │   │   ├── login/page.tsx       # Login page
│   │   │   ├── register/page.tsx    # Registration page
│   │   │   ├── layout.tsx           # Root layout
│   │   │   └── page.tsx             # Home page
│   │   ├── components/
│   │   │   ├── ui/                  # Base UI components
│   │   │   ├── dashboard/           # Dashboard components
│   │   │   └── chat/                # Chat components
│   │   ├── hooks/
│   │   │   ├── useAuth.ts           # Auth hook
│   │   │   └── useTransactions.ts   # Transactions hook
│   │   ├── lib/
│   │   │   ├── api-client.ts        # API client
│   │   │   └── store.ts             # Zustand store
│   │   └── styles/
│   │       └── globals.css          # Global styles
│   ├── package.json                 # Node dependencies
│   ├── tsconfig.json                # TypeScript config
│   ├── next.config.js               # Next.js config
│   ├── tailwind.config.ts           # Tailwind config
│   └── README.md                    # Frontend documentation
│
├── docker/
│   ├── Dockerfile.backend           # Backend container
│   ├── Dockerfile.frontend          # Frontend container
│   ├── docker-compose.yml           # Docker Compose setup
│   └── .env.example                 # Environment template
│
└── docs/
    ├── API_DOCUMENTATION.md         # API reference
    ├── DEPLOYMENT.md                # Deployment guide
    ├── ARCHITECTURE.md              # Architecture details
    └── DEVELOPMENT_GUIDE.md         # Development guidelines
```

## 📚 Database Schema

### Users Table
```sql
- id (PK): Integer
- email (UNIQUE): String
- username (UNIQUE): String
- hashed_password: String
- full_name: String (Optional)
- is_active: Boolean
- is_verified: Boolean
- created_at: DateTime
- updated_at: DateTime
```

### Transactions Table
```sql
- id (PK): Integer
- user_id (FK): Integer
- amount: Float
- category: String (enum)
- description: String
- merchant: String
- transaction_date: DateTime
- is_recurring: Boolean
- is_subscription: Boolean
- is_anomaly: Boolean
- anomaly_score: Float
- ai_categorized: Boolean
- created_at: DateTime
- updated_at: DateTime
```

### Budgets Table
```sql
- id (PK): Integer
- user_id (FK): Integer
- category: String
- monthly_limit: Float
- current_spent: Float
- month: String (YYYY-MM)
- alert_threshold: Float
- is_active: Boolean
- created_at: DateTime
- updated_at: DateTime
```

### Memories Table
```sql
- id (PK): Integer
- user_id (FK): Integer
- content: Text
- embedding: JSON
- memory_type: String
- importance_score: Float
- created_at: DateTime
- updated_at: DateTime
```

### AI_Logs Table
```sql
- id (PK): Integer
- user_id (FK): Integer
- action: String (enum)
- input_data: JSON
- output_data: JSON
- model_used: String
- tokens_used: Integer
- execution_time: Float
- success: Boolean
- error_message: Text
- created_at: DateTime
```

## 🔐 Security Features

- **JWT Authentication**: Secure token-based authentication
- **Password Hashing**: bcrypt password hashing
- **CORS Protection**: Cross-origin resource sharing configuration
- **Rate Limiting**: API rate limiting (can be added)
- **Input Validation**: Pydantic schema validation
- **SQL Injection Protection**: SQLAlchemy ORM prevents SQL injection
- **Environment Variables**: Sensitive data in environment files

## 🤖 AI Agents

### 1. Planner/Router Agent
- Routes user queries to appropriate specialized agents
- Understands user intent and financial concerns
- Determines primary and secondary agents needed

### 2. Budget Agent
- Analyzes budget status for categories
- Provides spending recommendations
- Generates budget alerts

### 3. Prediction Agent
- Forecasts future spending
- Identifies spending trends
- Predicts cash flow needs

### 4. Fraud Detection Agent
- Identifies suspicious transactions
- Calculates anomaly scores
- Alerts on unusual patterns

### 5. Subscription Manager
- Detects recurring subscriptions
- Tracks monthly subscription costs
- Recommends cancellations

### 6. Financial Advisor
- Provides personalized recommendations
- Answers financial questions
- Suggests savings opportunities

## 📊 API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get token
- `GET /api/v1/auth/me` - Get current user
- `POST /api/v1/auth/refresh-token` - Refresh token
- `POST /api/v1/auth/logout` - Logout

### Transactions
- `POST /api/v1/transactions` - Create transaction
- `GET /api/v1/transactions` - List transactions
- `GET /api/v1/transactions/{id}` - Get transaction
- `PUT /api/v1/transactions/{id}` - Update transaction
- `DELETE /api/v1/transactions/{id}` - Delete transaction
- `GET /api/v1/transactions/{id}/anomaly-check` - Check anomaly
- `GET /api/v1/transactions/analytics/overview` - Get analytics

### Budgets
- `POST /api/v1/budgets` - Create budget
- `GET /api/v1/budgets` - List budgets
- `GET /api/v1/budgets/{id}` - Get budget
- `PUT /api/v1/budgets/{id}` - Update budget
- `DELETE /api/v1/budgets/{id}` - Delete budget
- `GET /api/v1/budgets/{id}/status` - Get budget status

### Chat & AI
- `POST /api/v1/chat/message` - Send message to AI
- `GET /api/v1/chat/suggestions` - Get AI suggestions
- `POST /api/v1/chat/insights` - Generate insights

## 🚢 Deployment

See [DEPLOYMENT.md](docs/DEPLOYMENT.md) for detailed deployment instructions.

### Quick Docker Deployment
```bash
cd docker
docker-compose -f docker-compose.yml up -d
```

## 📖 Documentation

- [API Documentation](docs/API_DOCUMENTATION.md)
- [Architecture Guide](docs/ARCHITECTURE.md)
- [Deployment Guide](docs/DEPLOYMENT.md)
- [Development Guide](docs/DEVELOPMENT_GUIDE.md)

## 🛠️ Technology Stack

### Backend
- FastAPI 0.104+
- SQLAlchemy 2.0+
- Pydantic 2.0+
- LangGraph (Multi-agent orchestration)
- OpenAI API
- PostgreSQL 16
- Redis 7
- ChromaDB 0.4+

### Frontend
- Next.js 15
- React 18
- TypeScript 5
- TailwindCSS 3
- Recharts
- Shadcn UI
- Zustand (State management)

### Infrastructure
- Docker & Docker Compose
- PostgreSQL
- Redis
- ChromaDB

## 📝 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions are welcome! Please see CONTRIBUTING.md for guidelines.

## 📧 Support

For support, email support@aifinanceagent.com or open an issue on GitHub.

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Next.js Documentation](https://nextjs.org/docs)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

## 🔄 Update & Maintenance

The system is designed to be easily updatable:
- Database migrations via Alembic (can be added)
- API versioning support (/api/v1, /api/v2, etc.)
- Component-based frontend architecture
- Modular backend services

---

**Built for smarter financial management**  
