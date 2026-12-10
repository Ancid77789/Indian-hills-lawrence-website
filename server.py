#!/usr/bin/env python3
"""
Indian Hills Board Approval Backend Server
A simple Flask-based REST API for managing board member approvals.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os
from pathlib import Path
from uuid import uuid4

app = Flask(__name__)

# Configure CORS - Allow all origins for now, restrict in production
CORS(app, resources={
    r"/api/*": {
        "origins": [
            "http://localhost:5000", 
            "http://localhost:3000", 
            "http://localhost:8000", 
            "file://",
            "https://indianhillslawrence.com",
            "https://*.herokuapp.com"
        ],
        "methods": ["GET", "POST", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

# Configuration
DATA_DIR = Path(__file__).parent / 'data'
APPROVALS_FILE = DATA_DIR / 'approvals.json'
PORT = int(os.environ.get('PORT', 5000))

# Authorized board members
BOARD_MEMBERS = [
    'indianhillslawrence@gmail.com',
    'member2@gmail.com',
    'member3@gmail.com',
    'member4@gmail.com',
    'member5@gmail.com',
    'member6@gmail.com'
]

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)

def load_approvals():
    """Load approvals from JSON file."""
    if APPROVALS_FILE.exists():
        try:
            with open(APPROVALS_FILE, 'r') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading approvals: {e}")
            return []
    return []

def save_approvals(approvals):
    """Save approvals to JSON file."""
    try:
        with open(APPROVALS_FILE, 'w') as f:
            json.dump(approvals, f, indent=2)
        return True
    except Exception as e:
        print(f"Error saving approvals: {e}")
        return False

def is_board_member(email):
    """Check if email is authorized board member."""
    return email.lower() in [e.lower() for e in BOARD_MEMBERS]

# API Routes

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.utcnow().isoformat() + 'Z'
    })

@app.route('/api/approvals', methods=['GET'])
def get_all_approvals():
    """Get all approvals."""
    try:
        approvals = load_approvals()
        return jsonify(approvals)
    except Exception as e:
        return jsonify({'error': 'Failed to load approvals'}), 500

@app.route('/api/approvals/<email>', methods=['GET'])
def get_approval(email):
    """Get approval for specific board member."""
    try:
        approvals = load_approvals()
        approval = next(
            (a for a in approvals if a['email'].lower() == email.lower()),
            None
        )
        
        if approval:
            return jsonify(approval)
        else:
            return jsonify({'error': 'No approval found for this email'}), 404
    except Exception as e:
        return jsonify({'error': 'Failed to load approval'}), 500

@app.route('/api/approvals', methods=['POST'])
def submit_approval():
    """Submit a new approval."""
    try:
        data = request.get_json()
        email = data.get('email', '').strip()
        display_name = data.get('displayName', '').strip()
        framework = data.get('framework', '').strip()
        
        # Validation
        if not email:
            return jsonify({'error': 'Email is required'}), 400
        
        if not display_name:
            return jsonify({'error': 'Display name is required'}), 400
        
        if not framework:
            return jsonify({'error': 'Framework identifier is required'}), 400
        
        if not is_board_member(email):
            return jsonify({'error': 'Access denied: Not authorized as a board member'}), 403
        
        # Load existing approvals
        approvals = load_approvals()
        
        # Check if already approved
        existing_index = next(
            (i for i, a in enumerate(approvals)
             if a['email'].lower() == email.lower() and a['framework'] == framework),
            None
        )
        
        timestamp = datetime.utcnow().isoformat() + 'Z'
        
        if existing_index is not None:
            # Update existing
            approvals[existing_index].update({
                'displayName': display_name,
                'timestamp': timestamp,
                'updated': True
            })
        else:
            # Create new
            approvals.append({
                'id': str(uuid4()),
                'email': email.lower(),
                'displayName': display_name,
                'framework': framework,
                'timestamp': timestamp
            })
        
        # Save
        if save_approvals(approvals):
            approval = next(
                (a for a in approvals if a['email'].lower() == email.lower()),
                None
            )
            return jsonify({
                'success': True,
                'message': 'Approval recorded successfully',
                'approval': approval
            }), 201
        else:
            return jsonify({'error': 'Failed to save approval'}), 500
            
    except Exception as e:
        print(f"Error submitting approval: {e}")
        return jsonify({'error': 'Failed to submit approval'}), 500

@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get approval statistics."""
    try:
        approvals = load_approvals()
        
        # Group by framework
        by_framework = {}
        for approval in approvals:
            framework = approval.get('framework', 'unknown')
            if framework not in by_framework:
                by_framework[framework] = []
            
            by_framework[framework].append({
                'member': approval.get('displayName'),
                'email': approval.get('email'),
                'timestamp': approval.get('timestamp')
            })
        
        # Find last updated
        last_updated = None
        if approvals:
            timestamps = [a.get('timestamp') for a in approvals]
            last_updated = max(timestamps) if timestamps else None
        
        return jsonify({
            'totalApprovals': len(approvals),
            'byFramework': by_framework,
            'lastUpdated': last_updated
        })
    except Exception as e:
        return jsonify({'error': 'Failed to load statistics'}), 500

@app.route('/api/approvals/<email>/<framework>', methods=['DELETE'])
def delete_approval(email, framework):
    """Delete an approval (admin only)."""
    try:
        # Check admin token
        auth_header = request.headers.get('Authorization', '')
        expected_token = os.environ.get('ADMIN_TOKEN', 'admin-secret-key')
        
        if auth_header != f'Bearer {expected_token}':
            return jsonify({'error': 'Unauthorized'}), 403
        
        approvals = load_approvals()
        original_count = len(approvals)
        
        approvals = [
            a for a in approvals
            if not (a['email'].lower() == email.lower() and a['framework'] == framework)
        ]
        
        if len(approvals) == original_count:
            return jsonify({'error': 'Approval not found'}), 404
        
        if save_approvals(approvals):
            return jsonify({
                'success': True,
                'message': 'Approval removed'
            })
        else:
            return jsonify({'error': 'Failed to remove approval'}), 500
            
    except Exception as e:
        return jsonify({'error': 'Failed to remove approval'}), 500

@app.route('/board-approval-backend.html')
def serve_approval_page():
    """Serve the approval page."""
    with open('board-approval-backend.html', 'r') as f:
        return f.read()

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print(f"\n{'='*50}")
    print("Board Approval Server Running")
    print(f"{'='*50}")
    print(f"Port: {PORT}")
    print(f"Local URL: http://localhost:{PORT}")
    print(f"API Endpoint: http://localhost:{PORT}/api")
    print(f"Data stored in: {DATA_DIR}")
    print(f"{'='*50}\n")
    
    app.run(host='127.0.0.1', port=PORT, debug=False)
