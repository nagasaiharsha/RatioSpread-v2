# Deployment Guide

## Production Deployment Checklist

### 1. Environment Setup

#### Backend Configuration
Create a production `.env` file with your credentials:

```bash
# Shoonya API Credentials
SHOONYA_USER_ID=your_production_user_id
SHOONYA_PASSWORD=your_production_password
SHOONYA_VENDOR_CODE=your_vendor_code
SHOONYA_API_KEY=your_api_key
SHOONYA_IMEI=your_imei

# Dhan API Credentials
DHAN_CLIENT_ID=your_dhan_client_id
DHAN_ACCESS_TOKEN=your_dhan_access_token

# Trading Configuration
DEFAULT_EXCHANGE=NFO
DEFAULT_PRODUCT=NRML

# Server Configuration
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
```

### 2. Security Considerations

**IMPORTANT**: Before deploying to production:

1. **Enable Authentication**: Implement proper user authentication
   - Add JWT tokens or session-based auth
   - Protect all API endpoints
   - Add rate limiting

2. **Secure WebSocket**: 
   - Use WSS (WebSocket Secure) instead of WS
   - Implement authentication for WebSocket connections

3. **CORS Configuration**:
   - Update CORS settings in `backend/main.py`
   - Replace `allow_origins=["*"]` with your frontend URL

4. **API Keys Protection**:
   - Never commit `.env` file
   - Use environment variables or secret management service
   - Rotate credentials regularly

5. **Order Validation**:
   - Implement position limits
   - Add risk management rules
   - Validate order parameters

### 3. Backend Deployment

#### Using Docker (Recommended)

Create `Dockerfile` in the root:

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./backend/
COPY .env .

CMD ["python", "backend/main.py"]
```

Build and run:
```bash
docker build -t option-trading-backend .
docker run -d -p 8000:8000 --env-file .env option-trading-backend
```

#### Using Systemd (Linux)

Create service file `/etc/systemd/system/option-trading.service`:

```ini
[Unit]
Description=Option Trading Backend
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/your/app
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/python backend/main.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable option-trading
sudo systemctl start option-trading
```

#### Using PM2 (Process Manager)

```bash
pm2 start backend/main.py --name option-trading --interpreter python3
pm2 save
pm2 startup
```

### 4. Frontend Deployment

#### Build React App

```bash
cd frontend
npm install
npm run build
```

#### Serve with Nginx

Nginx configuration:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    # Frontend
    location / {
        root /path/to/frontend/build;
        try_files $uri /index.html;
    }

    # Backend API
    location /api/ {
        proxy_pass http://localhost:8000/api/;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    # WebSocket
    location /ws {
        proxy_pass http://localhost:8000/ws;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "Upgrade";
        proxy_set_header Host $host;
    }
}
```

#### Deploy to Vercel/Netlify

1. Build the frontend
2. Deploy the `build` folder
3. Update API URLs to point to your backend server
4. Configure environment variables

### 5. SSL/TLS Setup

Use Let's Encrypt for free SSL:

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

### 6. Monitoring and Logging

#### Setup Logging

Update `backend/main.py` to add structured logging:

```python
import logging
from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler('logs/app.log', maxBytes=10000000, backupCount=5)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)
```

#### Health Check Endpoint

Add to `backend/main.py`:

```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "dhan_connected": dhan_client.running,
        "shoonya_logged_in": shoonya_client.session_token is not None
    }
```

### 7. Database (Optional)

For production, consider adding a database to store:
- Order history
- User sessions
- Trading statistics
- Position management

Recommended: PostgreSQL or MongoDB

### 8. Backup Strategy

1. **Database Backups**: Daily automated backups
2. **Configuration Backups**: Version control for configs
3. **Log Archival**: Rotate and archive logs regularly

### 9. Performance Optimization

1. **Redis Cache**: Cache market data
2. **Connection Pooling**: For database connections
3. **Load Balancing**: Use Nginx or HAProxy for multiple backend instances
4. **CDN**: Serve frontend static files via CDN

### 10. Testing in Production

1. Start with paper trading / test account
2. Monitor for 24-48 hours
3. Implement alerts for errors
4. Gradually increase position sizes

## Cloud Deployment Options

### AWS
- EC2 for backend
- S3 + CloudFront for frontend
- RDS for database
- ElastiCache for Redis

### Google Cloud
- Compute Engine for backend
- Cloud Storage + CDN for frontend
- Cloud SQL for database

### DigitalOcean
- Droplet for backend
- Spaces for frontend
- Managed Database

## Post-Deployment

1. Monitor logs for errors
2. Set up alerts for system failures
3. Test all trading functionality
4. Implement automatic restarts
5. Schedule regular maintenance windows

## Support

For issues or questions:
- Check logs in `logs/` directory
- Review API responses
- Test WebSocket connection
- Verify API credentials

