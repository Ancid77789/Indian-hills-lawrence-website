# Board Member Approval Backend System

This is a secure backend solution for the Indian Hills Neighborhood Association's Board Member Approval system for the Records Retention and Archiving Framework.

## Features

✅ **Permanent Storage** - All approvals are stored securely on the backend server
✅ **Google OAuth Integration** - Uses Google Sign-In for secure authentication
✅ **RESTful API** - Clean API endpoints for managing approvals
✅ **Email Validation** - Only authorized board members can approve
✅ **Approval History** - Full audit trail with timestamps
✅ **Statistics** - View approval status and analytics
✅ **Fallback Mode** - Works in demo mode if server is offline

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (HTML/JS)                        │
│            (board-approval-backend.html)                     │
│  - Google OAuth Sign-In                                      │
│  - Approval Interface                                        │
│  - Real-time Status Updates                                  │
└──────────────────────────┬──────────────────────────────────┘
                           │
                    HTTP API (REST)
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                 Node.js Express Server                       │
│                   (server.js)                                │
│  - Google OAuth Verification                                │
│  - Board Member Validation                                  │
│  - Approval Processing                                      │
│  - Data Persistence                                         │
└──────────────────────────┬──────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────┐
│                   Data Storage                              │
│              (data/approvals.json)                          │
│  - Permanent approval records                               │
│  - Audit trail with timestamps                              │
│  - Board member information                                 │
└─────────────────────────────────────────────────────────────┘
```

## Installation

### Prerequisites

- Node.js 14+ ([Download](https://nodejs.org/))
- npm (comes with Node.js)
- Git

### Setup Steps

1. **Navigate to the project directory:**
   ```bash
   cd C:\Users\blueb\Documents\IHNA\Indian-hills-lawrence-website
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the server:**
   ```bash
   npm start
   ```

   Or for development with auto-reload:
   ```bash
   npm run dev
   ```

4. **The server will start on `http://localhost:3000`**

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

## Configuration

### Board Member Emails

Edit `server.js` and update the `BOARD_MEMBERS` array:

```javascript
const BOARD_MEMBERS = [
  'indianhillslawrence@gmail.com',
  'member2@gmail.com',
  'member3@gmail.com',
  'member4@gmail.com',
  'member5@gmail.com',
  'member6@gmail.com'
];
```

### CORS Origins

Update the `cors` middleware in `server.js` to include your domain:

```javascript
app.use(cors({
  origin: ['http://localhost:3000', 'http://localhost:5500', 'https://indianhillslawrence.com'],
  credentials: true
}));
```

### Environment Variables

Create a `.env` file for sensitive configuration:

```
PORT=3000
NODE_ENV=production
ADMIN_TOKEN=your-secret-admin-token
```

## API Endpoints

### 1. Get All Approvals
```
GET /api/approvals

Response:
[
  {
    "id": "uuid",
    "email": "member@gmail.com",
    "displayName": "John Doe",
    "framework": "records-retention-v1.0",
    "timestamp": "2026-12-10T01:02:58.000Z"
  }
]
```

### 2. Get Approval for Specific Member
```
GET /api/approvals/:email

Example: GET /api/approvals/indianhillslawrence@gmail.com

Response:
{
  "id": "uuid",
  "email": "indianhillslawrence@gmail.com",
  "displayName": "Board Member",
  "framework": "records-retention-v1.0",
  "timestamp": "2026-12-10T01:02:58.000Z"
}
```

### 3. Submit New Approval
```
POST /api/approvals
Content-Type: application/json

Body:
{
  "email": "member@gmail.com",
  "displayName": "John Doe",
  "framework": "records-retention-v1.0"
}

Response:
{
  "success": true,
  "message": "Approval recorded successfully",
  "approval": { ... }
}
```

### 4. Get Approval Statistics
```
GET /api/stats

Response:
{
  "totalApprovals": 3,
  "byFramework": {
    "records-retention-v1.0": [
      {
        "member": "John Doe",
        "email": "john@example.com",
        "timestamp": "2026-12-10T01:02:58.000Z"
      }
    ]
  },
  "lastUpdated": "2026-12-10T01:02:58.000Z"
}
```

### 5. Health Check
```
GET /api/health

Response:
{
  "status": "ok",
  "timestamp": "2026-12-10T01:04:34.312Z"
}
```

### 6. Delete Approval (Admin Only)
```
DELETE /api/approvals/:email/:framework
Authorization: Bearer admin-secret-key

Response:
{
  "success": true,
  "message": "Approval removed"
}
```

## Data Storage

Approvals are stored in `data/approvals.json` with the following format:

```json
[
  {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "indianhillslawrence@gmail.com",
    "displayName": "Board Member",
    "framework": "records-retention-v1.0",
    "timestamp": "2026-12-10T01:02:58.000Z"
  }
]
```

## Deployment Options

### Option 1: Local Testing
```bash
npm start
# Access at http://localhost:3000
# Open board-approval-backend.html in browser
```

### Option 2: Heroku Deployment
```bash
# Install Heroku CLI
npm install -g heroku

# Login to Heroku
heroku login

# Create app
heroku create indian-hills-approval

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

### Option 3: Vercel/Netlify
The server can be deployed as a serverless function.

### Option 4: Self-Hosted Server
Deploy to your own VPS or dedicated server with:
- Ubuntu/Linux OS
- Node.js installed
- PM2 for process management
- Nginx as reverse proxy
- SSL/TLS certificate

## Security Considerations

✅ **Email Validation** - Only authorized board members can submit approvals
✅ **CORS Protection** - Configured for specific origins
✅ **Admin Token** - Required for admin operations
✅ **Data Persistence** - Approvals saved to file with timestamp
✅ **Google OAuth** - Leverages Google's security infrastructure

### Production Recommendations

1. Use environment variables for sensitive data
2. Enable HTTPS/SSL
3. Set up database (MongoDB, PostgreSQL) instead of JSON files for scaling
4. Implement rate limiting
5. Add request logging
6. Set up backups
7. Monitor server health
8. Use PM2 or similar for process management

## Troubleshooting

### Server won't start
```bash
# Check if port 3000 is in use
netstat -ano | findstr :3000

# Kill process using port 3000 (Windows)
taskkill /PID <PID> /F

# Try different port
PORT=3001 npm start
```

### CORS errors
- Check that your domain is in the `cors` whitelist
- Ensure API_BASE_URL in HTML matches server URL
- For localhost, use `http://localhost:3000`

### Approvals not saving
- Check that `data/` directory exists and is writable
- Verify file permissions: `chmod 755 data/`
- Check server logs for errors

### Google Sign-In not working
- Verify Client ID is correct
- Check that redirect URI is registered in Google Cloud Console
- Ensure JavaScript libraries are loading (check browser console)

## Files

```
├── server.js                      # Express backend server
├── board-approval-backend.html    # Frontend with backend integration
├── board-approval-demo.html       # Demo version (no backend needed)
├── board-approval.html            # Original OAuth version
├── package.json                   # Node.js dependencies
├── data/
│   └── approvals.json            # Stored approvals (auto-created)
└── README.md                      # This file
```

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review server logs: Check console output when starting server
3. Check browser console for JavaScript errors
4. Verify network requests in browser DevTools

## License

© 2026 Indian Hills Neighborhood Association, Lawrence, Kansas
