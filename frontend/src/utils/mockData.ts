export const mockTransactions = [
    {
        id: 1,
        amount: 45.50,
        category: 'food',
        description: 'Whole Foods Market',
        merchant: 'Whole Foods',
        transaction_date: new Date().toISOString(),
        is_recurring: false,
        is_subscription: false,
        is_anomaly: false,
        anomaly_score: 0.0,
        ai_categorized: true
    },
    {
        id: 2,
        amount: 1200.00,
        category: 'housing',
        description: 'Monthly Rent',
        merchant: 'Property Management',
        transaction_date: new Date(Date.now() - 86400000 * 2).toISOString(),
        is_recurring: true,
        is_subscription: false,
        is_anomaly: false,
        anomaly_score: 0.0,
        ai_categorized: true
    },
    {
        id: 3,
        amount: 15.99,
        category: 'subscriptions',
        description: 'Netflix Subscription',
        merchant: 'Netflix',
        transaction_date: new Date(Date.now() - 86400000 * 5).toISOString(),
        is_recurring: true,
        is_subscription: true,
        is_anomaly: false,
        anomaly_score: 0.0,
        ai_categorized: true
    },
    {
        id: 4,
        amount: 850.00,
        category: 'shopping',
        description: 'Apple Store - MacBook Pro',
        merchant: 'Apple Store',
        transaction_date: new Date(Date.now() - 86400000 * 10).toISOString(),
        is_recurring: false,
        is_subscription: false,
        is_anomaly: true,
        anomaly_score: 0.85,
        ai_categorized: true
    },
    {
        id: 5,
        amount: 32.40,
        category: 'transport',
        description: 'Uber Ride',
        merchant: 'Uber',
        transaction_date: new Date(Date.now() - 86400000 * 1).toISOString(),
        is_recurring: false,
        is_subscription: false,
        is_anomaly: false,
        anomaly_score: 0.0,
        ai_categorized: true
    },
    {
        id: 6,
        amount: 120.00,
        category: 'utilities',
        description: 'Electric Bill',
        merchant: 'ConEd',
        transaction_date: new Date(Date.now() - 86400000 * 15).toISOString(),
        is_recurring: true,
        is_subscription: false,
        is_anomaly: false,
        anomaly_score: 0.0,
        ai_categorized: true
    },
    {
        id: 7,
        amount: 25.00,
        category: 'entertainment',
        description: 'Movie Tickets',
        merchant: 'AMC Theatres',
        transaction_date: new Date(Date.now() - 86400000 * 3).toISOString(),
        is_recurring: false,
        is_subscription: false,
        is_anomaly: false,
        anomaly_score: 0.0,
        ai_categorized: true
    },
    {
        id: 8,
        amount: 200.00,
        category: 'savings',
        description: 'Transfer to Savings',
        merchant: 'Ally Bank',
        transaction_date: new Date(Date.now() - 86400000 * 20).toISOString(),
        is_recurring: true,
        is_subscription: false,
        is_anomaly: false,
        anomaly_score: 0.0,
        ai_categorized: true
    }
];

export const mockBudgets = [
    { category: 'food', spent: 450, limit: 600 },
    { category: 'transport', spent: 180, limit: 300 },
    { category: 'shopping', spent: 950, limit: 500 },
    { category: 'utilities', spent: 120, limit: 200 },
    { category: 'entertainment', spent: 150, limit: 300 },
];

export const mockInsights = [
    {
        title: "Budget Alert: Shopping",
        description: "You've exceeded your shopping budget by $450 this month due to the Apple Store purchase.",
        severity: "critical",
        action: "Adjust Budgets"
    },
    {
        title: "Subscription Detected",
        description: "New recurring charge from 'Disney+' ($13.99) identified. Would you like to track this?",
        severity: "info",
        action: "Track Subscription"
    },
    {
        title: "Savings Goal Progress",
        description: "Great job! You've reached 85% of your 'Emergency Fund' goal for this month.",
        severity: "info",
        action: "View Goals"
    }
];
