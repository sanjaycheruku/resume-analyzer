import sys
import os

# Add backend directory to sys.path so app.py and dependencies can be imported
backend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend"))
if backend_path not in sys.path:
    sys.path.insert(0, backend_path)

from app import app

# Vercel WSGI entry point
# (Vercel automatically picks up the 'app' variable)
