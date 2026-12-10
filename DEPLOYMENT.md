# Backend Deployment Guide

Complete instructions for setting up and deploying the Board Approval Backend system.

## Table of Contents

1. [Local Setup](#local-setup-windows)
2. [Testing](#testing)
3. [Production Deployment](#production-deployment)
4. [Troubleshooting](#troubleshooting)

---

## Local Setup (Windows)

### Prerequisites

- **Python 3.8+** (Download from https://www.python.org/)
  - ⚠️ IMPORTANT: Check "Add Python to PATH" during installation

### Quick Start (Easiest Method)

1. **Double-click `run-server.bat`**
   - This will automatically:
     - Check Python installation
     - Create virtual environment
     - Install dependencies
     - Start the server

2. **Keep the command window open** (server runs in this window)

3. **Open in browser:**
   ```
   file:///C:/Users/blueb/Documents/IHNA/Indian-hills-lawrence-website/board-approval-backend.html
   ```

4. **You should see:**
   - "✓ Server: Online" in the top right
   - Backend status showing secure approval storage

### Manual Setup

If `run-server.bat` doesn't work:

```bash
# 1. Open Command Prompt in project directory
cd C:\Users\blueb\Documents\IHNA\Indian-hills-lawrence-website

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create data directory
mkdir data

# 6. Start server
python server.py
```

Expected output:
```
==================================================
Board Approval Server Running
==================================================
Port: 5000
Local URL: http://localhost:5000
API Endpoint: http://localhost:5000/api
Data stored in: ...\data
==================================================
```

---

## Testing

### 1. Check Server Status

**In Browser:**
Navigate to: `http://localhost:5000/api/health`

Expected response:
```json
{
  "status": "ok",
  "timestamp": "2026-12-10T01:04:34.312Z"
}
```

### 2. Test Full Approval Flow

1. Open: `file:///.../board-approval-backend.html`
2. You should see "✓ Server: Online"
3. Try approving as a board member
4. Should see success message
5. Check approval list updates

### 3. Test API with Browser Console

Open browser DevTools (F12) and paste:

```javascript
// Get all approvals
fetch('http://localhost:5000/api/approvals')
  .then(r => r.json())
  .then(d => console.log(d))

// Get statistics
fetch('http://localhost:5000/api/stats')
  .then(r => r.json())
  .then(d => console.log(d))
```

### 4. Test API with Command Line

```bash
# Get all approvals
curl http://localhost:5000/api/approvals

# Get specific approval
curl http://localhost:5000/api/approvals/indianhillslawrence@gmail.com

# Get statistics
curl http://localhost:5000/api/stats
```

---

## Production Deployment

### Option 1: Heroku (Easiest Cloud Deployment)

**Requirements:**
- Heroku account (free: https://www.heroku.com/)
- Git installed (https://git-scm.com/)

**Steps:**

1. **Install Heroku CLI:**
   - Download from https://devcenter.heroku.com/articles/heroku-cli

2. **Login to Heroku:**
   ```bash
   heroku login
   ```

3. **Create Heroku app:**
   ```bash
   heroku create indian-hills-approval
   ```

4. **Deploy:**
   ```bash
   git push heroku main
   ```

5. **View logs:**
   ```bash
   heroku logs --tail
   ```

6. **Access your app:**
   ```
   https://indian-hills-approval.herokuapp.com/api/health
   ```

7. **Update your HTML to use the production URL:**
   
   Edit `board-approval-backend.html` and change:
   ```javascript
   const API_BASE_URL = 'https://indian-hills-approval.herokuapp.com/api';
   ```

### Option 2: Vercel (Serverless Deployment)

**Requirements:**
- Vercel account (free: https://vercel.com/)

**Steps:**

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Deploy:**
   ```bash
   vercel
   ```

3. **Follow prompts**

4. **Update your HTML with the provided URL**

### Option 3: Self-Hosted Linux Server

**Requirements:**
- Linux VPS (AWS EC2, DigitalOcean, Linode, etc.)
- Root/sudo access
- Domain name (optional)

**Setup:**

1. **SSH into server:**
   ```bash
   ssh root@your-server-ip
   ```

2. **Install Python and dependencies:**
   ```bash
   apt update
   apt install python3 python3-pip python3-venv git
   ```

3. **Clone or upload project:**
   ```bash
   git clone https://github.com/YourRepo/Indian-hills-lawrence-website.git
   cd Indian-hills-lawrence-website
   ```

4. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   mkdir -p data
   ```

5. **Install and configure process manager:**
   ```bash
   pip install gunicorn
   ```

6. **Create systemd service file:**
   
   Create `/etc/systemd/system/board-approval.service`:
   ```ini
   [Unit]
   Description=Indian Hills Board Approval Server
   After=network.target
   
   [Service]
   Type=notify
   User=www-data
   WorkingDirectory=/path/to/Indian-hills-lawrence-website
   ExecStart=/path/to/Indian-hills-lawrence-website/venv/bin/gunicorn --bind 127.0.0.1:5000 server:app
   Restart=always
   RestartSec=10
   
   [Install]
   WantedBy=multi-user.target
   ```

7. **Enable and start service:**
   ```bash
   systemctl enable board-approval
   systemctl start board-approval
   systemctl status board-approval
   ```

8. **Setup Nginx reverse proxy:**
   
   Create `/etc/nginx/sites-available/board-approval`:
   ```nginx
   server {
       listen 80;
       server_name yourdomain.com;
   
       location /api {
           proxy_pass http://127.0.0.1:5000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   
       location / {
           root /path/to/Indian-hills-lawrence-website;
       }
   }
   ```

9. **Enable site:**
   ```bash
   ln -s /etc/nginx/sites-available/board-approval /etc/nginx/sites-enabled/
   nginx -t
   systemctl restart nginx
   ```

10. **Setup SSL with Let's Encrypt:**
    ```bash
    apt install certbot python3-certbot-nginx
    certbot --nginx -d yourdomain.com
    ```

### Option 4: Docker Deployment

**Requirements:**
- Docker installed
- Docker Hub account (optional)

**Steps:**

1. **Build image:**
   ```bash
   docker build -t board-approval .
   ```

2. **Run container:**
   ```bash
   docker run -d -p 5000:5000 -v $(pwd)/data:/app/data board-approval
   ```

3. **Push to Docker Hub:**
   ```bash
   docker tag board-approval:latest yourusername/board-approval:latest
   docker push yourusername/board-approval:latest
   ```

4. **Deploy anywhere:**
   ```bash
   docker pull yourusername/board-approval:latest
   docker run -d -p 5000:5000 -v data:/app/data yourusername/board-approval:latest
   ```

---

## Production Checklist

Before going live, verify:

- [ ] Server is running and healthy
- [ ] API endpoints respond correctly
- [ ] HTTPS/SSL is enabled
- [ ] CORS is properly configured
- [ ] Board member emails are correct
- [ ] Data directory has write permissions
- [ ] Backups are configured
- [ ] Admin token is secure
- [ ] Monitoring/logging is setup
- [ ] Email notifications configured (optional)

---

## Monitoring

### Check Server Status

```bash
# Manual check
curl https://yourdomain.com/api/health

# Monitor logs (Linux)
tail -f /var/log/board-approval.log
```

### Automated Health Checks

Configure monitoring service (UptimeRobot, Pingdom, etc.):
- Monitor URL: `https://yourdomain.com/api/health`
- Interval: Every 5 minutes
- Alert if: Response not "ok"

---

## Backups

### Automated Backup Script

**Linux (`backup.sh`):**
```bash
#!/bin/bash
BACKUP_DIR="/backups/board-approval"
DATA_DIR="/path/to/data"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR
cp -r $DATA_DIR $BACKUP_DIR/approvals_$DATE
tar -czf $BACKUP_DIR/approvals_$DATE.tar.gz $BACKUP_DIR/approvals_$DATE

# Keep only last 30 days
find $BACKUP_DIR -name "approvals_*.tar.gz" -mtime +30 -delete
```

**Run daily with cron:**
```bash
# Edit crontab
crontab -e

# Add line:
0 2 * * * /path/to/backup.sh
```

**Windows (`backup.bat`):**
```batch
@echo off
set BACKUP_DIR=C:\Backups\board-approval
set DATA_DIR=C:\Users\blueb\Documents\IHNA\Indian-hills-lawrence-website\data
set DATE=%date:~10,4%%date:~4,2%%date:~7,2%_%time:~0,2%%time:~3,2%%time:~6,2%

mkdir "%BACKUP_DIR%" 2>nul
xcopy "%DATA_DIR%" "%BACKUP_DIR%\approvals_%DATE%\" /E /I /Y
```

---

## Troubleshooting

### Server Won't Start

**Error: "Port 5000 already in use"**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux
lsof -i :5000
kill -9 <PID>

# Use different port
PORT=5001 python server.py
```

**Error: "ModuleNotFoundError: No module named 'flask'**
```bash
# Activate virtual environment and reinstall
source venv/bin/activate  # Linux
venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

### CORS Errors

Add your domain to `server.py`:
```python
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:5000", "https://yourdomain.com"],
        ...
    }
})
```

### Approvals Not Saving

1. Check data directory exists: `ls -la data/`
2. Check permissions: `chmod 755 data/`
3. Check disk space: `df -h`
4. Check server logs for errors

### API Returns 403 "Access Denied"

Verify email is in `BOARD_MEMBERS` list in `server.py`:
```python
BOARD_MEMBERS = [
    'correct-email@example.com',  # Must match exactly (case-insensitive)
]
```

---

## Security Best Practices

✅ Use HTTPS/SSL in production
✅ Keep admin token secret
✅ Regularly update Python packages
✅ Use strong passwords for server access
✅ Enable firewall
✅ Monitor access logs
✅ Regular backups
✅ Limit CORS to trusted domains
✅ Use environment variables for sensitive data

---

## Support

For issues:
1. Check server logs
2. Review error messages
3. Test API endpoints manually
4. Check CORS configuration
5. Verify firewall/network settings
