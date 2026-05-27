# Development Guide

## Getting Started

### Prerequisites
- Python 3.11+
- Node.js 20+
- PostgreSQL 16
- Redis 7
- Git
- A code editor (VS Code recommended)

### IDE Setup

**VS Code Extensions:**
- Python
- Pylance
- FastAPI
- Prettier
- ESLint
- Tailwind CSS IntelliSense
- Thunder Client (for API testing)

---

## Backend Development

### Project Structure

```
backend/
├── app/
│   ├── api/v1/
│   │   ├── endpoints/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py
│   │   │   ├── transactions.py
│   │   │   ├── budgets.py
│   │   │   └── chat.py
│   │   └── api.py
│   ├── agents/
│   │   ├── agents.py          # Agent definitions
│   │   └── workflow.py        # Workflow orchestration
│   ├── core/
│   │   ├── config.py          # Configuration
│   │   └── security.py        # Auth & security
│   ├── db/
│   │   └── database.py        # Database setup
│   ├── models/
│   │   └── models.py          # SQLAlchemy models
│   ├── schemas/
│   │   └── schemas.py         # Pydantic schemas
│   ├── services/
│   │   └── service.py         # Business logic
│   ├── tools/
│   │   └── finance_tools.py   # LangGraph tools
│   ├── utils/
│   │   ├── analytics.py       # Analytics functions
│   │   └── cache.py           # Caching utilities
│   └── main.py                # FastAPI app
├── tests/
└── requirements.txt
```

### Setup Instructions

1. **Create virtual environment:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Setup environment:**
```bash
cp .env.example .env
# Edit .env with your settings
```

4. **Initialize database:**
```bash
python -c "from app.db.database import init_db; asyncio.run(init_db())"
```

5. **Run development server:**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### API Development Workflow

1. **Define schema** in `app/schemas/schemas.py`:
```python
class MySchema(BaseModel):
    field: str
    value: int
```

2. **Create database model** in `app/models/models.py`:
```python
class MyModel(Base):
    __tablename__ = "my_table"
    id = Column(Integer, primary_key=True)
    field = Column(String)
    value = Column(Integer)
```

3. **Add service method** in `app/services/service.py`:
```python
class MyService:
    @staticmethod
    def create_item(db: Session, item: MySchema) -> MyModel:
        db_item = MyModel(**item.dict())
        db.add(db_item)
        db.commit()
        db.refresh(db_item)
        return db_item
```

4. **Create endpoint** in `app/api/v1/endpoints/my_endpoint.py`:
```python
@router.post("/items", response_model=MySchema)
async def create_item(
    item: MySchema,
    payload: dict = Depends(verify_token),
    db: Session = Depends(get_db)
):
    user_id = int(payload.get("sub"))
    return MyService.create_item(db, item)
```

5. **Register endpoint** in `app/api/v1/api.py`:
```python
from app.api.v1.endpoints import my_endpoint
api_router.include_router(my_endpoint.router)
```

### Testing

Create tests in `backend/tests/`:

```python
# tests/test_auth.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register():
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "username": "test",
            "password": "password123"
        }
    )
    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"
```

Run tests:
```bash
pytest backend/tests/ -v
```

### Database Migrations

For production, use Alembic for migrations:

```bash
# Initialize Alembic
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Add new column"

# Apply migrations
alembic upgrade head
```

### Adding New AI Agents

1. **Define agent class** in `app/agents/agents.py`:
```python
class MyAgent:
    def __init__(self):
        self.llm = get_llm()
    
    async def analyze(self, state: FinanceAgentState) -> str:
        # Implementation
        pass
```

2. **Register in workflow** in `app/agents/workflow.py`:
```python
async def _execute_agent(self, agent_name, state, routing_result):
    if agent_name == "my_agent":
        return await self.my_agent.analyze(state)
```

### Code Style

- Use Black for formatting: `black app/`
- Use isort for imports: `isort app/`
- Use pylint for linting: `pylint app/`

---

## Frontend Development

### Project Structure

```
frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx         # Root layout
│   │   ├── page.tsx           # Home page
│   │   ├── dashboard/
│   │   ├── login/
│   │   └── register/
│   ├── components/
│   │   ├── ui/                # Base components
│   │   ├── dashboard/         # Dashboard components
│   │   └── chat/              # Chat components
│   ├── hooks/
│   │   ├── useAuth.ts
│   │   └── useTransactions.ts
│   ├── lib/
│   │   ├── api-client.ts
│   │   └── store.ts
│   └── styles/
│       └── globals.css
├── package.json
├── tsconfig.json
├── next.config.js
├── tailwind.config.ts
└── postcss.config.js
```

### Setup Instructions

1. **Install dependencies:**
```bash
cd frontend
npm install
```

2. **Setup environment:**
```bash
cat > .env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NODE_ENV=development
EOF
```

3. **Run development server:**
```bash
npm run dev
```

4. **Open browser:**
Navigate to http://localhost:3000

### Component Development

**Creating a new component:**

```tsx
// src/components/MyComponent.tsx
'use client';

import React from 'react';
import clsx from 'clsx';

interface MyComponentProps {
  title: string;
  isLoading?: boolean;
}

export const MyComponent: React.FC<MyComponentProps> = ({
  title,
  isLoading = false
}) => {
  return (
    <div className={clsx('p-4', isLoading && 'opacity-50')}>
      <h2 className="text-xl font-bold">{title}</h2>
    </div>
  );
};

export default MyComponent;
```

### Using Hooks

```tsx
// src/hooks/useMyData.ts
import { useFinanceStore } from '@/lib/store';
import { apiClient } from '@/lib/api-client';

export const useMyData = () => {
  const { myData, setMyData } = useFinanceStore();

  const fetchData = async () => {
    const data = await apiClient.getMyData();
    setMyData(data);
  };

  return { myData, fetchData };
};

// Usage in component
'use client';
import { useMyData } from '@/hooks/useMyData';

export function MyPage() {
  const { myData, fetchData } = useMyData();
  
  useEffect(() => {
    fetchData();
  }, []);
  
  return <div>{myData?.title}</div>;
}
```

### Form Handling

```tsx
'use client';

import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { zodResolver } from '@hookform/resolvers/zod';

const schema = z.object({
  email: z.string().email(),
  password: z.string().min(8)
});

export function LoginForm() {
  const { register, handleSubmit, formState: { errors } } = useForm({
    resolver: zodResolver(schema)
  });

  const onSubmit = (data) => {
    // Handle submit
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)}>
      <input {...register('email')} />
      {errors.email && <span>{errors.email.message}</span>}
    </form>
  );
}
```

### State Management

```tsx
// Using Zustand store
import { useAuthStore } from '@/lib/store';

export function UserProfile() {
  const { user, setUser } = useAuthStore();

  return <div>{user?.email}</div>;
}
```

### API Integration

```tsx
// Making API calls
'use client';

import { apiClient } from '@/lib/api-client';

export function MyComponent() {
  const [data, setData] = useState(null);

  const loadData = async () => {
    try {
      const result = await apiClient.getTransactions();
      setData(result);
    } catch (error) {
      console.error(error);
    }
  };

  useEffect(() => {
    loadData();
  }, []);

  return <div>{data?.items?.length} transactions</div>;
}
```

### Styling

Use TailwindCSS classes:

```tsx
<div className="bg-white rounded-lg shadow p-6 hover:shadow-lg transition-shadow">
  <h2 className="text-2xl font-bold mb-4 text-gray-900">Title</h2>
  <p className="text-gray-600">Content</p>
</div>
```

### Testing

```tsx
// tests/components/MyComponent.test.tsx
import { render, screen } from '@testing-library/react';
import MyComponent from '@/components/MyComponent';

describe('MyComponent', () => {
  it('renders correctly', () => {
    render(<MyComponent title="Test" />);
    expect(screen.getByText('Test')).toBeInTheDocument();
  });
});
```

Run tests:
```bash
npm test
```

### Code Style

```bash
# Format code
npm run format

# Lint
npm run lint

# Type check
npm run type-check
```

---

## Common Tasks

### Adding a New Feature

1. **Design the database schema**
2. **Create SQLAlchemy models**
3. **Create Pydantic schemas**
4. **Implement service methods**
5. **Create API endpoints**
6. **Build frontend components**
7. **Write tests**
8. **Document API**

### Debugging

**Backend:**
```python
import logging
logger = logging.getLogger(__name__)
logger.debug("Debug message")
logger.error("Error message")
```

**Frontend:**
```tsx
console.log('Debug:', data);
console.error('Error:', error);
```

### Performance Optimization

**Backend:**
- Use pagination for list endpoints
- Cache frequently accessed data in Redis
- Use database indexes
- Profile with cProfile

**Frontend:**
- Use React.memo for components
- Code splitting with dynamic imports
- Image optimization
- Bundle analysis with webpack-bundle-analyzer

---

## Git Workflow

### Branch naming
- `feature/user-auth`
- `fix/budget-calculation`
- `docs/api-documentation`

### Commit messages
```
feat: Add user authentication
fix: Correct budget calculation
docs: Update API documentation
style: Format code with Black
refactor: Extract service logic
test: Add transaction tests
```

### Pull Request Process
1. Create feature branch
2. Make changes and commit
3. Push to repository
4. Create pull request
5. Wait for code review
6. Merge to main

---

## Documentation Standards

- Write docstrings for all functions
- Update README when adding features
- Add API endpoint documentation
- Include code examples
- Document configuration options

---

## Troubleshooting

### Backend errors

**ModuleNotFoundError**
```bash
pip install -r requirements.txt
```

**Database connection**
```bash
psql -U ai_finance -h localhost ai_finance
```

### Frontend errors

**Module not found**
```bash
rm -rf node_modules package-lock.json
npm install
```

**Build failures**
```bash
npm run type-check
npm run lint:fix
```

---

## Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [TailwindCSS Documentation](https://tailwindcss.com/docs)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
