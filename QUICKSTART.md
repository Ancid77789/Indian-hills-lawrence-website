# Quick Start Guide - Board Approval Backend

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies (Windows)

Double-click `setup.bat` and wait for it to complete. This will:
- Check Node.js installation
- Install all required packages
- Create the data directory

### Step 2: Start the Server

**Option A - Using Command Prompt:**
```bash
npm start
```

**Option B - Using npm script:**
```bash
npm run dev
```

**Expected Output:**
```
========================================
Board Approval Server Running
========================================
Port: 3000
Local URL: http://localhost:3000
API Endpoint: http://localhost:3000/api
Data stored in: ./data
========================================
```

### Step 3: Open the Application

1. Open your web browser
2. Navigate to: `file:///C:/Users/blueb/Documents/IHNA/Indian-hills-lawrence-website/board-approval-backend.html`
3. You should see a "✓ Server: Online" indicator in the top right

### Step 4: Test the System

1. The page will show "Demo Mode" - enter a test email or use:
   - Email: `indianhillslawrence@gmail.com`
   - Name: `Board Member`

2. Click "Sign In"

3. Review the framework

4. Click "✓ Approve Framework"

5. See the approval recorded with timestamp

## 🔧 Configuration

### Add Board Members

Edit `server.js` and find this section:

```javascript
const BOARD_MEMBERS = [
  'indianhillslawrence@gmail.com',
  'member2@gmail.com',
  // Add more emails here
];
```

Then restart the server.

### Change Server Port

If port 3000 is busy, use a different port:

```bash
# Windows
set PORT=3001 && npm start

# macOS/Linux
PORT=3001 npm start
```

## 📁 Project Files

```
├── server.js                    ← Backend server (do not edit unless needed)
├── board-approval-backend.html  ← Open this in browser to test
├── package.json                 ← Project dependencies
├── setup.bat                    ← Run this first (Windows)
├── setup.sh                     ← Run this first (macOS/Linux)
├── data/
│   └── approvals.json          ← Stored approvals (auto-created)
└── BACKEND_README.md           ← Full technical documentation
```

## 🧪 Testing

### Manual Testing in Browser

1. Open browser DevTools (F12)
2. Go to "Network" tab
3. Click "Approve Framework"
4. Watch the POST request to `/api/approvals`
5. Check the Response tab to see the confirmation

### Testing API with curl

```bash
# Get all approvals
curl http://localhost:3000/api/approvals

# Get specific approval
curl http://localhost:3000/api/approvals/indianhillslawrence@gmail.com

# Check server status
curl http://localhost:3000/api/health

# Get statistics
curl http://localhost:3000/api/stats
```

## ⚠️ Troubleshooting

### "Port 3000 is already in use"

**Solution:**
```bash
# Find process using port 3000
netstat -ano | findstr :3000

# Kill the process (replace XXXX with the PID)
taskkill /PID XXXX /F

# Try different port
set PORT=3001 && npm start
```

### "Cannot find module 'express'"

**Solution:**
Make sure you ran the setup script:
```bash
npm install
```

### Server shows "Offline" but it's running

**Solution:**
1. Check the API_BASE_URL in `board-approval-backend.html`
2. For localhost, it should be: `http://localhost:3000/api`
3. If running on different port, update the HTML file

### Approvals not saving

**Solution:**
1. Make sure the `data/` directory exists
2. Check file permissions (data directory should be writable)
3. Check server console for error messages

## 🔐 Security Notes

✅ **Board Member Validation** - Only approved emails can submit
✅ **Google OAuth** - Uses industry-standard authentication
✅ **Data Persistence** - Approvals saved permanently
✅ **Timestamp Tracking** - Full audit trail

**For Production:**
- Use HTTPS/SSL
- Keep admin token secret
- Regularly backup the `data/approvals.json` file
- Monitor server logs

## 📞 Support

For more detailed information, see:
- `BACKEND_README.md` - Full technical documentation
- Server console output - Check for error messages
- Browser DevTools - Network and Console tabs for debugging

## ✨ Next Steps

1. **Customize Board Members** - Add all board member emails
2. **Deploy to Production** - See deployment section in BACKEND_README.md
3. **Set Up Backups** - Backup the `data/` directory regularly
4. **Monitor Approvals** - Use `/api/stats` endpoint to track progress
