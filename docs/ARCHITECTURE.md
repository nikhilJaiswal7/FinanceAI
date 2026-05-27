# Architecture & System Design

## System Overview

The AI Finance Agent is a modern, scalable financial management system built with microservices principles. It combines real-time transaction analysis with AI-powered financial insights.

```
┌────────────────────────────────────────────────────────────────┐
│                     Client Layer                               │
│  ┌──────────────────┐        ┌─────────────────────────────┐  │
│  │  Web Browser     │        │ Mobile App (Future)          │  │
│  │  (Next.js 15)    │        │ (React Native/Flutter)       │  │
│  └──────────────────┘        └─────────────────────────────┘  │
└────────────────────────────────────────────────────────────────┘
           ↓↑ (HTTPS/REST)           ↓↑
┌────────────────────────────────────────────────────────────────┐
│                  API Layer                                     │
│           FastAPI with JWT Authentication                      │
│  • Rate Limiting                                               │
│  • Input Validation (Pydantic)                                 │
│  • CORS Configuration                                          │
│  • Request Logging                                             │
└────────────────────────────────────────────────────────────────┘
           ↓↑
┌────────────────────────────────────────────────────────────────┐
│              Business Logic Layer                              │
│  ┌────────────────────────────────────────────────────────┐   │
│  │         Multi-Agent System (LangGraph)                │   │
│  │                                                        │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐           │   │
│  │  │ Planner  │→ │ Budget   │→ │Prediction│           │   │
│  │  │ Agent    │  │ Agent    │  │ Agent    │           │   │
│  │  └──────────┘  └──────────┘  └──────────┘           │   │
│  │                                      ↓               │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐           │   │
│  │  │ Fraud    │→ │Subscription│→ │Financial │          │   │
│  │  │ Detection│  │ Manager    │  │ Advisor  │          │   │
│  │  └──────────┘  └──────────┘  └──────────┘           │   │
│  │                                                        │   │
│  └────────────────────────────────────────────────────────┘   │
│                          ↓↑                                    │
│  ┌────────────────────────────────────────────────────────┐   │
│  │  Service Layer                                         │   │
│  │  • UserService      • BudgetService                   │   │
│  │  • TransactionService • MemoryService                  │   │
│  │  • AILogService                                        │   │
│  └────────────────────────────────────────────────────────┘   │
└────────────────────────────────────────────────────────────────┘
           ↓↑
┌────────────────────────────────────────────────────────────────┐
│              Data Access Layer                                 │
│  ┌──────────────────────────────────────────────────────┐    │
│  │   SQLAlchemy ORM (Database Abstraction)              │    │
│  │   • Transactions  • Budgets                          │    │
│  │   • Users         • Memories                         │    │
│  │   • AI Logs                                          │    │
│  └──────────────────────────────────────────────────────┘    │
└────────────────────────────────────────────────────────────────┘
           ↓↑           ↓↑           ↓↑
┌─────────────────┐ ┌──────────┐ ┌────────────────┐
│  PostgreSQL     │ │  Redis   │ │   ChromaDB     │
│  (Primary DB)   │ │(Cache &  │ │(Vector Search)│
│  (Relational)   │ │Sessions) │ │(Embeddings)    │
└─────────────────┘ └──────────┘ └────────────────┘
```

---

## Component Details

### 1. Frontend (Next.js 15)

**Architecture:**
```
src/
├── app/              (App Router - Server/Client Components)
├── components/       (Reusable React Components)
├── hooks/            (Custom React Hooks)
├── lib/              (Utilities & State Management)
└── styles/           (Global Styles)
```

**Key Features:**
- Server-side rendering for better SEO
- Client-side interactivity with React
- Zustand for state management
- Axios for API communication
- TailwindCSS for styling
- Type-safe with TypeScript

**Data Flow:**
```
User Input → Component → Hook → API Client → State Update → Re-render
```

### 2. API Layer (FastAPI)

**Request Processing:**
```
HTTP Request
    ↓
Route Handler (Endpoint)
    ↓
Pydantic Validation
    ↓
JWT Authentication (if required)
    ↓
Service Layer Call
    ↓
Database Query
    ↓
Response Serialization
    ↓
HTTP Response
```

**Middleware Stack:**
```
1. CORS Middleware
2. Authentication Middleware (JWT)
3. Request Logging Middleware
4. Error Handling Middleware
```

### 3. Business Logic (LangGraph Multi-Agent System)

**Agent Architecture:**

```
User Query
    ↓
Planner/Router Agent
├─ Analyzes Intent
├─ Determines Agent(s) Needed
└─ Routes to Appropriate Agent(s)
    ├→ Budget Agent
    ├→ Prediction Agent
    ├→ Fraud Detection Agent
    ├→ Subscription Manager
    └→ Financial Advisor
        ↓
    [Tool Execution]
    ├─ categorize_expense
    ├─ analyze_budget_status
    ├─ detect_anomaly
    ├─ predict_spending
    ├─ detect_subscriptions
    └─ get_financial_advice
        ↓
    [AI Processing with OpenAI]
        ↓
    Response Generation
        ↓
    Return to Client
```

**Agent Communication:**
- State machine-based coordination
- Tool execution and results sharing
- Context preservation across agents

### 4. Data Layer (PostgreSQL, Redis, ChromaDB)

**Database Schema Relationships:**

```
User (1) ──→ (N) Transaction
 │           │
 ├─→ (N) Budget
 │
 ├─→ (N) Memory
 │
 └─→ (N) AILog
```

**Data Storage Strategy:**

| Data Type | Storage | Reason |
|-----------|---------|--------|
| User Data | PostgreSQL | Relational, transactional |
| Transactions | PostgreSQL | Historical records |
| Budgets | PostgreSQL | ACID compliance |
| Session Cache | Redis | Fast access |
| API Response Cache | Redis | Performance |
| Memory Embeddings | ChromaDB | Vector similarity search |
| Financial Memories | ChromaDB | Semantic search |
| AI Logs | PostgreSQL | Historical audit |

---

## Data Flow Examples

### 1. User Registration Flow

```
Frontend (Register Form)
    ↓
POST /auth/register {email, username, password}
    ↓
FastAPI Endpoint
    ├─ Validate Input (Pydantic)
    ├─ Check Email Uniqueness
    ├─ Hash Password
    └─ Create User in PostgreSQL
    ↓
Return User Object
    ↓
Frontend Redirects to Dashboard
```

### 2. Transaction Creation with AI Categorization

```
Frontend (Add Transaction Form)
    ↓
POST /transactions {amount, merchant, description, ...}
    ↓
FastAPI Endpoint
    ├─ Validate Input
    ├─ Create Transaction Record
    ├─ Trigger AI Categorization
    │  ├─ Call LangGraph Workflow
    │  ├─ Route to Expense Categorizer Agent
    │  ├─ Execute categorize_expense Tool
    │  ├─ Call OpenAI API
    │  ├─ Get Category & Confidence
    │  └─ Update Transaction
    ├─ Log AI Action (AILog table)
    └─ Return Updated Transaction
    ↓
Frontend Shows Categorized Transaction
```

### 3. Chat/Financial Advisor Query

```
Frontend (Chat Input)
    ↓
POST /chat/message {message, conversation_history}
    ↓
FastAPI Endpoint
    ├─ Store Message in Cache
    └─ Call LangGraph Workflow
        ├─ Planner Agent Analyzes Intent
        │  ├─ Determines Context Needed
        │  └─ Routes to Appropriate Agent(s)
        ├─ Financial Advisor Agent
        │  ├─ Retrieves User's Financial Memory (ChromaDB)
        │  ├─ Analyzes Transaction History
        │  ├─ Executes Relevant Tools
        │  └─ Calls OpenAI for Response Generation
        ├─ Additional Agents (Prediction, Budget, etc.)
        │  └─ Provide Supporting Analysis
        └─ Aggregate Results
    ├─ Extract Insights & Suggestions
    ├─ Format Response
    ├─ Cache Response
    └─ Log AI Action
    ↓
Return {response, insights, suggested_actions, confidence}
    ↓
Frontend Displays Response with Formatting
```

### 4. Analytics & Anomaly Detection

```
Frontend (Dashboard Load)
    ↓
GET /transactions/analytics/overview?days=30
    ↓
FastAPI Endpoint
    ├─ Fetch Transactions from PostgreSQL
    ├─ Calculate Statistics
    │  ├─ Total Spending
    │  ├─ Average Transaction
    │  └─ By-Category Breakdown
    ├─ Call Fraud Detection Agent
    │  ├─ Retrieve Category Statistics
    │  ├─ Execute detect_anomaly Tool
    │  ├─ Calculate Z-Scores
    │  ├─ Flag Anomalies
    │  └─ Generate Insights
    ├─ Identify Trends
    └─ Cache Results in Redis
    ↓
Return {total_spent, by_category, anomalies, trends}
    ↓
Frontend Renders Charts & Insights
```

---

## AI Agent Workflow

### Multi-Agent Coordination

```
Step 1: Intent Recognition
├─ Planner Agent Analyzes User Query
├─ Determines Financial Domain (Budget, Fraud, Prediction, etc.)
└─ Identifies Required Data & Tools

Step 2: Agent Selection
├─ Primary Agent Selection
├─ Secondary Agent Determination
└─ Tool Set Preparation

Step 3: Tool Execution
├─ Gather Required Data
├─ Execute Financial Tools
│  ├─ Data Analysis
│  ├─ Statistical Calculations
│  └─ Pattern Recognition
└─ Store Results in Shared State

Step 4: AI Processing
├─ Send Context to OpenAI
├─ Include Tool Results
├─ Include User Financial Memory
└─ Generate Personalized Response

Step 5: Response Compilation
├─ Format Main Response
├─ Extract Insights
├─ Generate Suggestions
├─ Calculate Confidence Score
└─ Cache for Future Reference

Step 6: Logging
├─ Log Agent Actions
├─ Store Tool Results
├─ Track Token Usage
└─ Record Execution Time
```

---

## Security Architecture

### Authentication & Authorization

```
Client Request
    ↓
Extract JWT Token from Header
    ↓
Verify JWT Signature
├─ Check Secret Key
├─ Verify Expiration
└─ Validate Payload
    ↓
Extract User ID
    ↓
Load User from Cache/Database
    ↓
Attach User to Request Context
    ↓
Process Request with User Context
```

### Data Protection

- **In Transit**: HTTPS/TLS Encryption
- **At Rest**: Database encryption + bcrypt password hashing
- **In Cache**: Redis AUTH + optional encryption
- **In Logs**: Sensitive data masking

### Access Control

```
Public Endpoints
├─ GET /health
├─ POST /auth/register
└─ POST /auth/login

Protected Endpoints
├─ All /transactions
├─ All /budgets
├─ All /chat
└─ User can only access their own data
```

---

## Performance Optimization

### Caching Strategy

```
1. API Response Caching (Redis)
   ├─ Transactions List Cache: 5 minutes
   ├─ Budget Status Cache: 10 minutes
   ├─ Analytics Cache: 30 minutes
   └─ Chat History Cache: Session duration

2. Database Query Optimization
   ├─ Indexed Columns: user_id, transaction_date, category
   ├─ Query Pagination: Default 100 items
   └─ Connection Pooling: 20 connections

3. Frontend Performance
   ├─ Code Splitting
   ├─ Image Optimization
   ├─ Bundle Caching
   └─ Service Workers
```

### Scalability Considerations

```
Current Architecture (Single Server):
├─ Frontend: 1 instance
├─ Backend: 1 instance
├─ Database: 1 PostgreSQL instance
├─ Cache: 1 Redis instance
└─ Vector DB: 1 ChromaDB instance

Scalable Architecture (Enterprise):
├─ Frontend: Multiple instances behind CDN
├─ Backend: Multiple instances with load balancer
├─ Database: PostgreSQL Cluster (Primary-Replica)
├─ Cache: Redis Cluster for distributed caching
├─ Vector DB: ChromaDB with replication
└─ Message Queue: For async processing
```

---

## Error Handling

### Error Categories

```
1. Validation Errors (400)
   ├─ Invalid input format
   ├─ Missing required fields
   └─ Out-of-range values

2. Authentication Errors (401)
   ├─ Missing token
   ├─ Invalid token
   └─ Expired token

3. Authorization Errors (403)
   ├─ Insufficient permissions
   └─ Account not verified

4. Resource Errors (404)
   ├─ Resource not found
   └─ Deleted resource

5. Server Errors (500)
   ├─ Database connection failure
   ├─ External API failure
   └─ Unhandled exceptions
```

### Error Recovery

```
Database Error
    ↓
Log Error with Context
    ↓
Attempt Retry (if transient)
    ├─ Connection Pool: 3 retries
    └─ External API: 5 retries
    ↓
If Retry Fails
    ├─ Return Cached Response (if available)
    ├─ Graceful Degradation
    └─ User-Friendly Error Message
```

---

## Deployment Architecture

### Development Environment
```
Local Machine
├─ Frontend: localhost:3000
├─ Backend: localhost:8000
├─ PostgreSQL: localhost:5432
├─ Redis: localhost:6379
└─ ChromaDB: localhost:8001
```

### Production Environment
```
Cloud Infrastructure (AWS/GCP/Azure)
├─ Frontend: CloudFront + S3
├─ Backend: ECS/Kubernetes + Auto-scaling
├─ Database: RDS (PostgreSQL)
├─ Cache: ElastiCache (Redis)
├─ Vector DB: Managed ChromaDB or Self-hosted
├─ Monitoring: CloudWatch/Datadog
└─ Load Balancer: Application Load Balancer
```

---

## Technology Choices Rationale

| Component | Technology | Reason |
|-----------|-----------|--------|
| API | FastAPI | Async support, automatic docs, validation |
| ORM | SQLAlchemy | Flexible, powerful, widely adopted |
| Database | PostgreSQL | ACID compliance, JSON support, reliability |
| Frontend | Next.js | SSR, file-based routing, TypeScript support |
| Styling | TailwindCSS | Utility-first, responsive, modern |
| AI | LangGraph | Multi-agent orchestration, state management |
| LLM | OpenAI | Best-in-class models, reliability |
| Vector DB | ChromaDB | Easy integration, semantic search |
| Cache | Redis | High performance, versatile data types |
| Containerization | Docker | Consistency, easy deployment, scaling |

---

## Future Enhancements

### Short-term (1-3 months)
- [ ] Email notifications
- [ ] Transaction bulk import (CSV/Excel)
- [ ] Recurring transaction automation
- [ ] Mobile app (React Native)
- [ ] Advanced analytics dashboard

### Medium-term (3-6 months)
- [ ] Investment tracking
- [ ] Cryptocurrency support
- [ ] Bank account integration (Plaid)
- [ ] Spending goals with gamification
- [ ] Financial advisor premium features

### Long-term (6-12 months)
- [ ] Multi-currency support
- [ ] Tax optimization recommendations
- [ ] Retirement planning
- [ ] Machine learning model fine-tuning
- [ ] Marketplace integration
