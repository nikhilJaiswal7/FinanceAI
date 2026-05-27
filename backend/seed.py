import asyncio
from datetime import datetime, timedelta
import random
from sqlalchemy.orm import Session
from app.db.database import SessionLocal, engine, Base
from app.models.models import User, Transaction, Budget, TransactionCategory
from app.core.security import get_password_hash
import uuid

# Ensure tables exist
Base.metadata.create_all(bind=engine)

def seed_data():
    db = SessionLocal()
    try:
        # Check if test user exists
        user = db.query(User).filter(User.email == "test@example.com").first()
        if not user:
            user = User(
                email="test@example.com",
                username="testuser",
                hashed_password=get_password_hash("password123"),
                full_name="Test User",
                is_active=True,
                is_verified=True
            )
            db.add(user)
            db.commit()
            db.refresh(user)
            print("OK Created test user: test@example.com / password123")
        else:
            print("OK Test user already exists")

        # Delete existing transactions and budgets for this user to avoid duplicates if re-run
        db.query(Transaction).filter(Transaction.user_id == user.id).delete()
        db.query(Budget).filter(Budget.user_id == user.id).delete()
        db.commit()

        # Add Comprehensive Budgets for multiple months
        current_month = datetime.now()
        months = [current_month - timedelta(days=60), current_month - timedelta(days=30), current_month]
        
        budgets = []
        for month in months:
            month_str = month.strftime("%Y-%m")
            budgets.extend([
                Budget(user_id=user.id, category=TransactionCategory.FOOD, monthly_limit=600.0, month=month_str),
                Budget(user_id=user.id, category=TransactionCategory.TRANSPORT, monthly_limit=300.0, month=month_str),
                Budget(user_id=user.id, category=TransactionCategory.UTILITIES, monthly_limit=250.0, month=month_str),
                Budget(user_id=user.id, category=TransactionCategory.ENTERTAINMENT, monthly_limit=300.0, month=month_str),
                Budget(user_id=user.id, category=TransactionCategory.SHOPPING, monthly_limit=500.0, month=month_str),
                Budget(user_id=user.id, category=TransactionCategory.HEALTH, monthly_limit=200.0, month=month_str),
                Budget(user_id=user.id, category=TransactionCategory.SUBSCRIPTIONS, monthly_limit=150.0, month=month_str),
                Budget(user_id=user.id, category=TransactionCategory.HOUSING, monthly_limit=2000.0, month=month_str),
            ])
        
        db.add_all(budgets)
        db.flush()
        
        # Define comprehensive merchants
        merchants_data = {
            TransactionCategory.FOOD: [
                ("Whole Foods", 25, 75),
                ("Trader Joe's", 20, 60),
                ("Local Restaurant", 30, 150),
                ("Uber Eats", 15, 50),
                ("Starbucks", 5, 10),
                ("Chipotle", 10, 15),
                ("Pizza Hut", 20, 35),
                ("Panera Bread", 10, 20),
                ("Grocery Store", 40, 100),
                ("Farmer's Market", 20, 50),
            ],
            TransactionCategory.TRANSPORT: [
                ("Uber", 15, 50),
                ("Lyft", 15, 50),
                ("Shell Gas", 40, 70),
                ("Chevron", 40, 70),
                ("Transit Card", 50, 100),
                ("Parking Meter", 5, 20),
                ("Car Insurance", 100, 150),
            ],
            TransactionCategory.UTILITIES: [
                ("Electric Co", 60, 120),
                ("Water Co", 30, 60),
                ("Internet Provider", 40, 80),
                ("Phone Provider", 50, 100),
                ("Gas Company", 40, 100),
            ],
            TransactionCategory.ENTERTAINMENT: [
                ("Netflix", 15, 15),
                ("Spotify", 10, 10),
                ("Movie Theater", 20, 40),
                ("Concert Tickets", 50, 200),
                ("Steam Games", 5, 60),
                ("Disney+", 15, 15),
                ("Hulu", 10, 10),
                ("Amusement Park", 60, 150),
            ],
            TransactionCategory.SHOPPING: [
                ("Amazon", 10, 200),
                ("Target", 20, 100),
                ("Walmart", 30, 100),
                ("H&M", 30, 150),
                ("Nike Store", 50, 200),
                ("Best Buy", 50, 500),
                ("Zara", 30, 150),
                ("ASOS", 20, 100),
                ("Gap", 30, 100),
            ],
            TransactionCategory.HEALTH: [
                ("CVS Pharmacy", 10, 80),
                ("Walgreens", 10, 80),
                ("Gym Membership", 40, 60),
                ("Doctor Visit", 50, 300),
                ("Dentist", 100, 500),
                ("Yoga Studio", 15, 30),
            ],
            TransactionCategory.SUBSCRIPTIONS: [
                ("Amazon Prime", 14, 14),
                ("Gym Membership", 50, 50),
                ("Cloud Storage", 10, 20),
                ("Software License", 20, 100),
                ("Magazine Subscription", 5, 20),
            ],
            TransactionCategory.HOUSING: [
                ("Rent", 2000, 2000),
                ("Home Insurance", 100, 150),
                ("Maintenance", 50, 300),
                ("Furniture Store", 100, 500),
            ],
            TransactionCategory.EDUCATION: [
                ("Udemy", 10, 100),
                ("Coursera", 20, 50),
                ("Book Store", 15, 50),
            ],
            TransactionCategory.INVESTMENTS: [
                ("Stock Broker", 100, 5000),
                ("Bitcoin Exchange", 50, 2000),
            ],
            TransactionCategory.SAVINGS: [
                ("Savings Transfer", 100, 500),
            ],
            TransactionCategory.INSURANCE: [
                ("Health Insurance", 200, 400),
                ("Auto Insurance", 100, 200),
            ],
        }

        transactions = []
        now = datetime.now()
        
        # Generate regular transactions (daily/weekly spending)
        for i in range(250):  # Generate 250 transactions over the last 90 days
            days_ago = random.randint(0, 90)
            tx_date = now - timedelta(days=days_ago)
            category = random.choice(list(TransactionCategory))
            
            # Use appropriate merchants or generic fallback
            merchant_info = random.choice(merchants_data.get(category, [("Generic Merchant", 10, 100)]))
            merchant_name = merchant_info[0]
            amount = round(random.uniform(merchant_info[1], merchant_info[2]), 2)
            
            is_subscription = category == TransactionCategory.SUBSCRIPTIONS
            is_recurring = category in [TransactionCategory.SUBSCRIPTIONS, TransactionCategory.UTILITIES, TransactionCategory.HOUSING]
            
            tx = Transaction(
                user_id=user.id,
                amount=amount,
                category=category,
                description=f"{merchant_name} - {category.value.capitalize()}",
                merchant=merchant_name,
                transaction_date=tx_date,
                is_recurring=is_recurring,
                is_subscription=is_subscription,
                ai_categorized=True,
                is_anomaly=False
            )
            transactions.append(tx)
        
        # Add anomalies (unusual large transactions)
        anomaly_dates = [now - timedelta(days=x) for x in [5, 15, 35, 60, 75]]
        for anomaly_date in anomaly_dates:
            category = random.choice([TransactionCategory.SHOPPING, TransactionCategory.ENTERTAINMENT])
            merchant_info = random.choice(merchants_data.get(category, [("Store", 100, 500)]))
            merchant_name = merchant_info[0]
            
            tx = Transaction(
                user_id=user.id,
                amount=round(random.uniform(500, 2000), 2),  # Unusually high
                category=category,
                description=f"{merchant_name} - LARGE PURCHASE",
                merchant=merchant_name,
                transaction_date=anomaly_date,
                is_recurring=False,
                is_subscription=False,
                ai_categorized=True,
                is_anomaly=True,
                anomaly_score=round(random.uniform(0.7, 0.99), 2)
            )
            transactions.append(tx)
        
        db.add_all(transactions)
        db.commit()
        
        # Update budget current_spent values
        for budget in budgets:
            total_spent = 0
            for tx in transactions:
                if (tx.category == budget.category and 
                    tx.transaction_date.strftime("%Y-%m") == budget.month):
                    total_spent += tx.amount
            budget.current_spent = total_spent
        
        db.commit()
        
        print(f"OK Added {len(budgets)} budgets across 3 months")
        print(f"OK Added {len(transactions)} transactions")
        print(f"  - Regular transactions: {len([t for t in transactions if not t.is_anomaly])}")
        print(f"  - Anomalous transactions: {len([t for t in transactions if t.is_anomaly])}")
        print(f"  - Subscriptions: {len([t for t in transactions if t.is_subscription])}")
        print("\nOK Database seeding complete!")
        
    except Exception as e:
        print(f"ERROR Error seeding data: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_data()
