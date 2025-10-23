#!/usr/bin/env python3
"""Quick start script for PunLink"""
import sys
import os

# Add the app directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

from app import app

if __name__ == '__main__':
    print("🔗 Starting PunLink on http://localhost:5001")
    print("📊 Stats available at http://localhost:5001/stats")
    print("")
    app.run(host='0.0.0.0', port=5001, debug=False)
