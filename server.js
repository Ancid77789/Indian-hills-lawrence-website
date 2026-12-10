const express = require('express');
const cors = require('cors');
const path = require('path');
const fs = require('fs');
const { v4: uuidv4 } = require('uuid');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors({
  origin: ['http://localhost:3000', 'http://localhost:5500', 'file://', 'https://indianhillslawrence.com'],
  credentials: true
}));
app.use(express.json());
app.use(express.static(path.join(__dirname)));

// Data storage directory
const dataDir = path.join(__dirname, 'data');
const approvalsFile = path.join(dataDir, 'approvals.json');

// Ensure data directory exists
if (!fs.existsSync(dataDir)) {
  fs.mkdirSync(dataDir);
}

// Initialize approvals file if it doesn't exist
if (!fs.existsSync(approvalsFile)) {
  fs.writeFileSync(approvalsFile, JSON.stringify([], null, 2));
}

// Load approvals from file
function loadApprovals() {
  try {
    const data = fs.readFileSync(approvalsFile, 'utf8');
    return JSON.parse(data);
  } catch (error) {
    console.error('Error loading approvals:', error);
    return [];
  }
}

// Save approvals to file
function saveApprovals(approvals) {
  try {
    fs.writeFileSync(approvalsFile, JSON.stringify(approvals, null, 2));
    return true;
  } catch (error) {
    console.error('Error saving approvals:', error);
    return false;
  }
}

// List of authorized board members
const BOARD_MEMBERS = [
  'indianhillslawrence@gmail.com',
  'member2@gmail.com',
  'member3@gmail.com',
  'member4@gmail.com',
  'member5@gmail.com',
  'member6@gmail.com'
];

// Validation middleware
function validateBoardMember(req, res, next) {
  const { email } = req.body;
  
  if (!email) {
    return res.status(400).json({ error: 'Email is required' });
  }
  
  if (!BOARD_MEMBERS.includes(email.toLowerCase())) {
    return res.status(403).json({ error: 'Access denied: Not authorized as a board member' });
  }
  
  next();
}

// API Endpoints

/**
 * GET /api/approvals
 * Get all approvals
 */
app.get('/api/approvals', (req, res) => {
  try {
    const approvals = loadApprovals();
    res.json(approvals);
  } catch (error) {
    res.status(500).json({ error: 'Failed to load approvals' });
  }
});

/**
 * GET /api/approvals/:email
 * Get approval status for a specific board member
 */
app.get('/api/approvals/:email', (req, res) => {
  try {
    const { email } = req.params;
    const approvals = loadApprovals();
    const approval = approvals.find(a => a.email.toLowerCase() === email.toLowerCase());
    
    if (approval) {
      res.json(approval);
    } else {
      res.status(404).json({ error: 'No approval found for this email' });
    }
  } catch (error) {
    res.status(500).json({ error: 'Failed to load approval' });
  }
});

/**
 * POST /api/approvals
 * Submit a new approval
 */
app.post('/api/approvals', validateBoardMember, (req, res) => {
  try {
    const { email, displayName, framework } = req.body;
    
    if (!displayName) {
      return res.status(400).json({ error: 'Display name is required' });
    }
    
    if (!framework) {
      return res.status(400).json({ error: 'Framework identifier is required' });
    }
    
    const approvals = loadApprovals();
    
    // Check if this board member has already approved
    const existingApprovalIndex = approvals.findIndex(
      a => a.email.toLowerCase() === email.toLowerCase() && 
           a.framework === framework
    );
    
    if (existingApprovalIndex !== -1) {
      // Update existing approval
      approvals[existingApprovalIndex] = {
        id: approvals[existingApprovalIndex].id,
        email: email.toLowerCase(),
        displayName,
        framework,
        timestamp: new Date().toISOString(),
        updated: true
      };
    } else {
      // Create new approval
      approvals.push({
        id: uuidv4(),
        email: email.toLowerCase(),
        displayName,
        framework,
        timestamp: new Date().toISOString()
      });
    }
    
    if (saveApprovals(approvals)) {
      const approval = approvals.find(a => a.email.toLowerCase() === email.toLowerCase());
      res.status(201).json({
        success: true,
        message: 'Approval recorded successfully',
        approval
      });
    } else {
      res.status(500).json({ error: 'Failed to save approval' });
    }
  } catch (error) {
    console.error('Error submitting approval:', error);
    res.status(500).json({ error: 'Failed to submit approval' });
  }
});

/**
 * DELETE /api/approvals/:email/:framework
 * Remove an approval (admin only - for testing/corrections)
 */
app.delete('/api/approvals/:email/:framework', (req, res) => {
  try {
    const { email, framework } = req.params;
    const authHeader = req.headers.authorization;
    
    // Simple token validation - in production, use proper JWT
    if (authHeader !== `Bearer ${process.env.ADMIN_TOKEN || 'admin-secret-key'}`) {
      return res.status(403).json({ error: 'Unauthorized' });
    }
    
    const approvals = loadApprovals();
    const filteredApprovals = approvals.filter(
      a => !(a.email.toLowerCase() === email.toLowerCase() && a.framework === framework)
    );
    
    if (filteredApprovals.length === approvals.length) {
      return res.status(404).json({ error: 'Approval not found' });
    }
    
    if (saveApprovals(filteredApprovals)) {
      res.json({ success: true, message: 'Approval removed' });
    } else {
      res.status(500).json({ error: 'Failed to remove approval' });
    }
  } catch (error) {
    res.status(500).json({ error: 'Failed to remove approval' });
  }
});

/**
 * GET /api/stats
 * Get approval statistics
 */
app.get('/api/stats', (req, res) => {
  try {
    const approvals = loadApprovals();
    
    // Count by framework
    const byFramework = {};
    approvals.forEach(approval => {
      if (!byFramework[approval.framework]) {
        byFramework[approval.framework] = [];
      }
      byFramework[approval.framework].push({
        member: approval.displayName,
        email: approval.email,
        timestamp: approval.timestamp
      });
    });
    
    res.json({
      totalApprovals: approvals.length,
      byFramework,
      lastUpdated: approvals.length > 0 
        ? new Date(Math.max(...approvals.map(a => new Date(a.timestamp))))
        : null
    });
  } catch (error) {
    res.status(500).json({ error: 'Failed to load statistics' });
  }
});

/**
 * GET /api/health
 * Health check endpoint
 */
app.get('/api/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

// Error handling middleware
app.use((err, req, res, next) => {
  console.error('Server error:', err);
  res.status(500).json({ 
    error: 'Internal server error',
    message: process.env.NODE_ENV === 'development' ? err.message : undefined
  });
});

// Start server
app.listen(PORT, () => {
  console.log(`\n========================================`);
  console.log(`Board Approval Server Running`);
  console.log(`========================================`);
  console.log(`Port: ${PORT}`);
  console.log(`Local URL: http://localhost:${PORT}`);
  console.log(`API Endpoint: http://localhost:${PORT}/api`);
  console.log(`Data stored in: ${dataDir}`);
  console.log(`========================================\n`);
});

module.exports = app;
