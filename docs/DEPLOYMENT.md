# Deployment Guide

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Docker Deployment](#docker-deployment)
3. [Manual Deployment](#manual-deployment)
4. [Production Configuration](#production-configuration)
5. [Environment Variables](#environment-variables)
6. [Database Setup](#database-setup)
7. [Monitoring & Logging](#monitoring--logging)
8. [Backup & Recovery](#backup--recovery)

---

## Prerequisites

### System Requirements
- Ubuntu 20.04 LTS or newer (or equivalent Linux distribution)
- 2GB RAM minimum, 4GB recommended
- 20GB disk space minimum
- Docker & Docker Compose (for containerized deployment)

### Required Services
- PostgreSQL 16
- Redis 7
- Python 3.11 (for manual deployment)
- Node.js 20 (for manual deployment)

### API Keys & Credentials
- OpenAI API Key
- Database credentials
- JWT Secret Key
- SMTP credentials (for email notifications)

---

## Docker Deployment

### 1. Quick Start

```bash
# Clone repository
git clone <repo-url>
cd ai-finance-agent

# Create environment file
cp docker/.env.example docker/.env

# Edit environment variables
nano docker/.env

# Start all services
docker-compose -f docker/docker-compose.yml up -d

# Check status
docker-compose -f docker/docker-compose.yml ps
```

### 2. Verify Deployment

```bash
# Check backend health
curl http://localhost:8000/health

# Check frontend
curl http://localhost:3000

# View logs
docker-compose -f docker/docker-compose.yml logs -f backend
docker-compose -f docker/docker-compose.yml logs -f frontend
```

### 3. Initial Setup

```bash
# Create database tables
docker-compose -f docker/docker-compose.yml exec backend \
  python -c "from app.db.database import init_db; init_db()"
```

### 4. Stop Services

```bash
# Stop all services
docker-compose -f docker/docker-compose.yml down

# Stop and remove volumes (careful - deletes data)
docker-compose -f docker/docker-compose.yml down -v
```

---

## Manual Deployment

### Backend Setup

1. **Create Python virtual environment**
```bash
cd backend
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure environment**
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. **Initialize database**
```bash
python -c "from app.db.database import init_db; init_db()"
```

5. **Run application**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Frontend Setup

1. **Install dependencies**
```bash
cd frontend
npm install
```

2. **Configure environment**
```bash
cat > .env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
NODE_ENV=production
EOF
```

3. **Build application**
```bash
npm run build
```

4. **Run application**
```bash
npm start
```

---

## Production Configuration

### 1. Nginx Reverse Proxy

Create `/etc/nginx/sites-available/ai-finance`:

```nginx
upstream backend {
    server localhost:8000;
}

upstream frontend {
    server localhost:3000;
}

server {
    listen 80;
    server_name yourdomain.com;
    
    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;
    
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    
    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    
    # Gzip compression
    gzip on;
    gzip_types text/plain text/css application/json application/javascript;
    
    # Frontend
    location / {
        proxy_pass http://frontend;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
    
    # Backend API
    location /api/ {
        proxy_pass http://backend;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/ai-finance /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 2. SSL Certificate

```bash
sudo certbot certonly --standalone -d yourdomain.com
```

### 3. Systemd Services

**Backend service** (`/etc/systemd/system/ai-finance-backend.service`):
```ini
[Unit]
Description=AI Finance Agent Backend
After=network.target postgresql.service redis.service

[Service]
Type=notify
User=www-data
WorkingDirectory=/opt/ai-finance/backend
Environment="PATH=/opt/ai-finance/backend/venv/bin"
ExecStart=/opt/ai-finance/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

**Frontend service** (`/etc/systemd/system/ai-finance-frontend.service`):
```ini
[Unit]
Description=AI Finance Agent Frontend
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/opt/ai-finance/frontend
Environment="NODE_ENV=production"
Environment="NEXT_PUBLIC_API_URL=https://yourdomain.com/api/v1"
ExecStart=/usr/bin/npm start
Restart=on-failure
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable services:
```bash
sudo systemctl daemon-reload
sudo systemctl enable ai-finance-backend ai-finance-frontend
sudo systemctl start ai-finance-backend ai-finance-frontend
```

---

## Environment Variables

### Backend (.env)

```env
# Database
DATABASE_URL=postgresql://user:password@postgres:5432/ai_finance
DATABASE_ECHO=False

# Redis
REDIS_URL=redis://redis:6379/0

# JWT
SECRET_KEY=your_super_secret_key_change_in_production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# OpenAI
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4

# ChromaDB
CHROMA_DB_PATH=/app/data/chroma_db

# CORS
CORS_ORIGINS=["https://yourdomain.com", "https://www.yourdomain.com"]

# Email (optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# Logging
LOG_LEVEL=INFO
LOG_FILE=/var/log/ai-finance/app.log

# AI Agent
MAX_AGENT_ITERATIONS=10
AGENT_TIMEOUT=30

# Environment
ENVIRONMENT=production
DEBUG=False
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=https://yourdomain.com/api/v1
NODE_ENV=production
```

---

## Database Setup

### PostgreSQL Initial Setup

```bash
# Connect to PostgreSQL
psql -U postgres

# Create user
CREATE USER ai_finance WITH PASSWORD 'secure_password';

# Create database
CREATE DATABASE ai_finance OWNER ai_finance;

# Grant privileges
GRANT ALL PRIVILEGES ON DATABASE ai_finance TO ai_finance;

# Exit
\q
```

### Backup Database

```bash
# Full backup
pg_dump -U ai_finance -h localhost ai_finance > backup_$(date +%Y%m%d_%H%M%S).sql

# Automated daily backups
0 2 * * * pg_dump -U ai_finance -h localhost ai_finance | gzip > /backups/ai_finance_$(date +\%Y\%m\%d).sql.gz
```

### Restore Database

```bash
psql -U ai_finance -h localhost ai_finance < backup.sql
```

---

## Monitoring & Logging

### Application Logs

```bash
# Backend logs
tail -f /var/log/ai-finance/app.log

# Nginx logs
tail -f /var/log/nginx/access.log
tail -f /var/log/nginx/error.log
```

### Health Checks

Create monitoring script (`/opt/monitoring/check_health.sh`):

```bash
#!/bin/bash

# Check backend
curl -f http://localhost:8000/health || echo "Backend down"

# Check frontend
curl -f http://localhost:3000 || echo "Frontend down"

# Check database
psql -U ai_finance -h localhost ai_finance -c "SELECT 1" || echo "Database down"

# Check Redis
redis-cli ping || echo "Redis down"
```

### Systemd Timer for Monitoring

```ini
[Unit]
Description=AI Finance Health Check Timer
OnBootSec=1min
OnUnitActiveSec=5min

[Timer]
OnBootSec=1min
OnUnitActiveSec=5min
```

---

## Backup & Recovery

### Automated Backups

```bash
#!/bin/bash
# Daily backup script

BACKUP_DIR="/backups"
DATE=$(date +%Y%m%d_%H%M%S)

# Database backup
pg_dump -U ai_finance ai_finance | gzip > $BACKUP_DIR/db_$DATE.sql.gz

# Application data backup
tar -czf $BACKUP_DIR/app_data_$DATE.tar.gz /opt/ai-finance/backend/data/

# Keep only last 30 days
find $BACKUP_DIR -type f -mtime +30 -delete
```

### Recovery Plan

1. Stop services
2. Restore database from backup
3. Restore application data
4. Restart services
5. Verify functionality

---

## Security Checklist

- [ ] Change all default passwords
- [ ] Update SECRET_KEY in environment
- [ ] Enable HTTPS with valid certificate
- [ ] Configure firewall
- [ ] Set up log rotation
- [ ] Enable database backups
- [ ] Configure monitoring alerts
- [ ] Set up fail2ban for Nginx
- [ ] Enable 2FA for admin accounts
- [ ] Regular security updates

---

## Troubleshooting

### Backend not starting

```bash
# Check logs
docker-compose logs backend

# Verify database connection
python -c "import psycopg2; psycopg2.connect('postgresql://user:pass@localhost/db')"

# Check port availability
lsof -i :8000
```

### Frontend blank page

```bash
# Check browser console for errors
# Verify API_URL in .env.local
# Check CORS configuration in backend
```

### Database connection issues

```bash
# Test connection
psql -U ai_finance -h localhost -d ai_finance -c "SELECT 1"

# Check PostgreSQL status
systemctl status postgresql
```

---

## Support & Resources

- FastAPI Docs: https://fastapi.tiangolo.com/
- Next.js Docs: https://nextjs.org/docs
- PostgreSQL Docs: https://www.postgresql.org/docs/
- Docker Docs: https://docs.docker.com/
