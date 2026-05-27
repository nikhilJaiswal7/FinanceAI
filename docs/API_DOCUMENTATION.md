# API Documentation

## Overview

The AI Finance Agent API is built with FastAPI and provides RESTful endpoints for managing finances, user authentication, and AI-powered financial analysis.

**Base URL**: `http://localhost:8000/api/v1`

**API Documentation**: `http://localhost:8000/docs` (Swagger UI)

## Authentication

All endpoints (except `/auth/register` and `/auth/login`) require authentication using JWT tokens.

### Header Format
```
Authorization: Bearer <your_access_token>
```

### Getting a Token

**Endpoint**: `POST /auth/login`

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

**Response**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "user",
    "full_name": "User Name",
    "is_active": true,
    "is_verified": false,
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": "2024-01-15T10:30:00Z"
  }
}
```

## Endpoints

### Authentication

#### Register User
**Endpoint**: `POST /auth/register`

```bash
curl -X POST "http://localhost:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "user",
    "password": "password123",
    "full_name": "User Name"
  }'
```

#### Login
**Endpoint**: `POST /auth/login`

See above.

#### Get Current User
**Endpoint**: `GET /auth/me`

```bash
curl -X GET "http://localhost:8000/api/v1/auth/me" \
  -H "Authorization: Bearer <token>"
```

#### Refresh Token
**Endpoint**: `POST /auth/refresh-token`

```bash
curl -X POST "http://localhost:8000/api/v1/auth/refresh-token" \
  -H "Authorization: Bearer <token>"
```

#### Logout
**Endpoint**: `POST /auth/logout`

```bash
curl -X POST "http://localhost:8000/api/v1/auth/logout" \
  -H "Authorization: Bearer <token>"
```

---

### Transactions

#### Create Transaction
**Endpoint**: `POST /transactions`

```bash
curl -X POST "http://localhost:8000/api/v1/transactions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 50.00,
    "category": "food",
    "description": "Lunch at restaurant",
    "merchant": "Pizza Palace",
    "transaction_date": "2024-01-15T12:30:00Z",
    "is_recurring": false,
    "is_subscription": false
  }'
```

**Response**:
```json
{
  "id": 1,
  "amount": 50.00,
  "category": "food",
  "description": "Lunch at restaurant",
  "merchant": "Pizza Palace",
  "transaction_date": "2024-01-15T12:30:00Z",
  "is_anomaly": false,
  "anomaly_score": 0.0,
  "ai_categorized": true,
  "created_at": "2024-01-15T12:30:00Z",
  "updated_at": "2024-01-15T12:30:00Z"
}
```

#### List Transactions
**Endpoint**: `GET /transactions`

Query Parameters:
- `skip` (int): Number of items to skip (default: 0)
- `limit` (int): Number of items to return (default: 100, max: 1000)
- `start_date` (ISO datetime): Filter by start date
- `end_date` (ISO datetime): Filter by end date
- `category` (string): Filter by category

```bash
curl -X GET "http://localhost:8000/api/v1/transactions?skip=0&limit=10&category=food" \
  -H "Authorization: Bearer <token>"
```

#### Get Transaction
**Endpoint**: `GET /transactions/{id}`

```bash
curl -X GET "http://localhost:8000/api/v1/transactions/1" \
  -H "Authorization: Bearer <token>"
```

#### Update Transaction
**Endpoint**: `PUT /transactions/{id}`

```bash
curl -X PUT "http://localhost:8000/api/v1/transactions/1" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "category": "entertainment",
    "description": "Updated description"
  }'
```

#### Delete Transaction
**Endpoint**: `DELETE /transactions/{id}`

```bash
curl -X DELETE "http://localhost:8000/api/v1/transactions/1" \
  -H "Authorization: Bearer <token>"
```

#### Check Transaction Anomaly
**Endpoint**: `GET /transactions/{id}/anomaly-check`

```bash
curl -X GET "http://localhost:8000/api/v1/transactions/1/anomaly-check" \
  -H "Authorization: Bearer <token>"
```

**Response**:
```json
{
  "transaction_id": 1,
  "is_anomaly": false,
  "anomaly_score": 0.15,
  "reason": "Normal transaction"
}
```

#### Get Expense Analytics
**Endpoint**: `GET /transactions/analytics/overview`

Query Parameters:
- `days` (int): Number of days to analyze (default: 30, max: 365)

```bash
curl -X GET "http://localhost:8000/api/v1/transactions/analytics/overview?days=30" \
  -H "Authorization: Bearer <token>"
```

**Response**:
```json
{
  "total_spent": 2345.67,
  "average_transaction": 58.64,
  "transactions_count": 40,
  "by_category": [
    {
      "category": "food",
      "amount": 450.00,
      "percentage": 19.2,
      "trend": "up"
    },
    {
      "category": "transport",
      "amount": 200.00,
      "percentage": 8.5,
      "trend": "stable"
    }
  ],
  "anomalies_detected": 3
}
```

---

### Budgets

#### Create Budget
**Endpoint**: `POST /budgets`

```bash
curl -X POST "http://localhost:8000/api/v1/budgets" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "category": "food",
    "monthly_limit": 500.00,
    "alert_threshold": 80.0
  }'
```

#### List Budgets
**Endpoint**: `GET /budgets`

Query Parameters:
- `month` (string): Filter by month (format: YYYY-MM)

```bash
curl -X GET "http://localhost:8000/api/v1/budgets?month=2024-01" \
  -H "Authorization: Bearer <token>"
```

#### Get Budget
**Endpoint**: `GET /budgets/{id}`

```bash
curl -X GET "http://localhost:8000/api/v1/budgets/1" \
  -H "Authorization: Bearer <token>"
```

#### Update Budget
**Endpoint**: `PUT /budgets/{id}`

```bash
curl -X PUT "http://localhost:8000/api/v1/budgets/1" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "monthly_limit": 600.00,
    "alert_threshold": 75.0
  }'
```

#### Delete Budget
**Endpoint**: `DELETE /budgets/{id}`

```bash
curl -X DELETE "http://localhost:8000/api/v1/budgets/1" \
  -H "Authorization: Bearer <token>"
```

#### Get Budget Status
**Endpoint**: `GET /budgets/{id}/status`

```bash
curl -X GET "http://localhost:8000/api/v1/budgets/1/status" \
  -H "Authorization: Bearer <token>"
```

**Response**:
```json
{
  "budget_id": 1,
  "category": "food",
  "limit": 500.00,
  "spent": 350.00,
  "remaining": 150.00,
  "percentage_spent": 70.0,
  "alert_level": "ok",
  "message": "On track with budget"
}
```

---

### Chat & AI

#### Send Message to AI
**Endpoint**: `POST /chat/message`

```bash
curl -X POST "http://localhost:8000/api/v1/chat/message" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "How can I save more on food expenses?",
    "conversation_history": []
  }'
```

**Response**:
```json
{
  "response": "Based on your spending patterns, here are ways to save on food: 1. Cook at home more often 2. Use grocery apps for discounts 3. Plan meals weekly",
  "insights": [
    {
      "title": "High Food Spending",
      "description": "Your food category is trending up",
      "severity": "warning",
      "recommendation": "Consider meal planning"
    }
  ],
  "suggested_actions": [
    "Review restaurant purchases",
    "Set grocery budget alerts"
  ],
  "confidence": 0.85
}
```

#### Get Suggestions
**Endpoint**: `GET /chat/suggestions`

```bash
curl -X GET "http://localhost:8000/api/v1/chat/suggestions" \
  -H "Authorization: Bearer <token>"
```

#### Generate Insights
**Endpoint**: `POST /chat/insights`

```bash
curl -X POST "http://localhost:8000/api/v1/chat/insights" \
  -H "Authorization: Bearer <token>"
```

---

## Error Handling

### Error Response Format
```json
{
  "detail": "Detailed error message",
  "status_code": 400,
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Common Status Codes
- `200`: Success
- `201`: Created
- `204`: No Content (successful delete)
- `400`: Bad Request
- `401`: Unauthorized
- `403`: Forbidden
- `404`: Not Found
- `422`: Validation Error
- `500`: Internal Server Error

---

## Rate Limiting

Current implementation has no rate limiting. Production deployment should include:
- Rate limiting middleware
- Recommended: 100 requests per minute per user
- Separate limits for different endpoints

---

## Data Models

### Transaction Categories
```
food, transport, utilities, entertainment, shopping, health, 
education, housing, subscriptions, investments, savings, insurance, other
```

### Severity Levels
```
info, warning, critical
```

### Alert Levels
```
ok, warning, critical
```

---

## Pagination

List endpoints support pagination:

```bash
# Get page 2 with 20 items per page
GET /transactions?skip=20&limit=20
```

---

## Filtering

Transactions support multiple filters:

```bash
# Filter by date range and category
GET /transactions?start_date=2024-01-01T00:00:00Z&end_date=2024-01-31T23:59:59Z&category=food
```

---

## Webhooks (Future)

Currently not implemented. Planned for future versions:
- Transaction alerts
- Budget threshold notifications
- Fraud detection alerts
