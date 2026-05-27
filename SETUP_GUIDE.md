# AI Finance Agent - Setup & Deployment Guide

## ✅ What Has Been Done

### 1. **Backend Fixes & Improvements**
- ✅ Fixed agent imports and error handling in `agents.py`
- ✅ Added fallback mock LLM when Google Gemini fails to load
- ✅ Improved error handling with try-catch blocks and JSON parsing
- ✅ Fixed `workflow.py` to properly fetch data from database
- ✅ Added method to fetch budgets, transactions, spending data from DB
- ✅ Updated chat endpoint to pass database session to workflow
- ✅ Proper async/await handling throughout

### 2. **Database & Seed Data**
- ✅ Created comprehensive seed script with 250+ transactions
- ✅ Added sample data across 3 months for better analytics
- ✅ Included anomalies, subscriptions, and various merchants
- ✅ Multiple budget categories with proper linking
- ✅ Test user: `test@example.com` / `password123`

### 3. **Frontend Modernization**
- ✅ Modern dark theme with gradient backgrounds
- ✅ Responsive sidebar navigation with mobile menu
- ✅ Updated dashboard with better statistics cards
- ✅ Improved chat interface with suggested prompts
- ✅ Modern animations and transitions
- ✅ Better responsive grid layouts
- ✅ Improved DashboardCards with better visuals
- ✅ Updated global CSS with custom animations

### 4. **Servers Running**
- ✅ Backend: http://localhost:8000 (FastAPI + Uvicorn)
- ✅ Frontend: http://localhost:4000 (Next.js 14)
- ✅ Both servers are running with auto-reload enabled

## 🚀 How to Run Locally

### Terminal 1: Start Backend
```bash
cd "C:\Users\asus\Desktop\Ai finance\backend"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### Terminal 2: Start Frontend
```bash
cd "C:\Users\asus\Desktop\Ai finance\frontend"
npm run dev
```

## 📚 API Endpoints

### Health Check
- GET `http://localhost:8000/health` - Check backend status

### Authentication
- POST `http://localhost:8000/api/v1/auth/login` - Login
- POST `http://localhost:8000/api/v1/auth/register` - Register

### Chat (Agents)
- POST `http://localhost:8000/api/v1/chat/message` - Send message to AI
  - Body: `{ "message": "your question here", "conversation_history": [] }`

### Transactions
- GET `http://localhost:8000/api/v1/transactions` - Get all transactions
- POST `http://localhost:8000/api/v1/transactions` - Create transaction

### Budgets
- GET `http://localhost:8000/api/v1/budgets` - Get all budgets
- POST `http://localhost:8000/api/v1/budgets` - Create budget

## 🔑 Test Credentials

```
Email: test@example.com
Password: password123
```

## 📊 AI Agents Available

1. **Budget Agent** - Analyzes budget status and overspending
2. **Prediction Agent** - Forecasts future spending patterns
3. **Fraud Detection Agent** - Detects anomalous transactions
4. **Subscription Manager** - Tracks recurring subscriptions
5. **Financial Advisor** - Provides personalized recommendations

## 🎨 UI Features

- **Dark Theme** with modern gradients
- **Responsive Design** - Mobile, tablet, and desktop
- **Real-time Chat** with AI advisor
- **Dashboard** with spending analytics
- **Budget Tracking** with visual progress bars
- **Transaction History** with categorization
- **Anomaly Detection** indicators

## 🔧 Environment Configuration

### Backend (.env)
```
DATABASE_URL=sqlite:///./ai_finance.db
GOOGLE_API_KEY=AIzaSyACfKovY7HiOTomgCTeEPhR5Nc0Ime2MNk
GEMINI_MODEL=gemini-1.5-flash
DEBUG=true
ENVIRONMENT=development
CORS_ORIGINS=["http://localhost:4000", "http://localhost:8000"]
```

## 📱 Frontend Features

- **Authentication** - Login/Register pages
- **Dashboard** - Main hub for financial data
- **Chat Interface** - Ask AI questions with suggested prompts
- **Analytics Charts** - Spending trends and category breakdown
- **Budget Cards** - Visual budget status per category
- **Recent Transactions** - Display with anomaly detection
- **Insights & Recommendations** - AI-generated suggestions
- **Theme Toggle** - Dark/Light mode

## 🧠 How to Test Agents

1. Go to `http://localhost:4000/login`
2. Login with: `test@example.com` / `password123`
3. Navigate to Dashboard
4. Click on the chat interface on the right
5. Ask questions like:
   - "What are my top spending categories?"
   - "Analyze my budget status"
   - "Find unusual transactions"
   - "Check my subscriptions"

## 🐛 Troubleshooting

### Backend won't start
1. Check Python version: `python --version` (should be 3.8+)
2. Install dependencies: `pip install -r requirements.txt`
3. Check if port 8000 is already in use
4. Check Google API Key is set in .env

### Frontend won't connect to backend
1. Ensure backend is running on `http://127.0.0.1:8000`
2. Check CORS settings in backend config
3. Check browser console for specific error messages
4. Verify port 8000 is accessible from localhost

### Agents not responding
1. Verify Google API key is valid
2. Check backend logs for errors
3. Ensure database has seed data
4. Try with test@example.com account

### Chat not working
1. Ensure you're logged in
2. Check backend API response in Network tab
3. Verify chat endpoint returns proper JSON
4. Check for CORS errors in console

## 📝 Next Steps

1. Deploy to production with proper environment variables
2. Set up database backups
3. Configure email for notifications
4. Add more sophisticated ML models
5. Implement subscription payment handling
6. Add mobile app

## 📞 Support

For issues or questions:
1. Check logs in `backend/logs/app.log`
2. Review browser console for frontend errors
3. Check Network tab for API errors
4. Verify environment configuration

---

**Last Updated:** May 21, 2026
**Status:** ✅ Ready for Testing
