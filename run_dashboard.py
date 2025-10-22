#!/usr/bin/env python3
"""
Simple script to run the School Dashboard System
"""

import sys
import os
import subprocess

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import flask
        import pandas
        import numpy
        import openpyxl
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def main():
    """Main function to run the dashboard"""
    print("🎓 School Dashboard System")
    print("=" * 40)
    
    # Check if we're in the right directory
    if not os.path.exists('app_optimized.py'):
        print("❌ Error: app_optimized.py not found")
        print("Please run this script from the school_dashboard directory")
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check if processed data exists
    if not os.path.exists('data/processed/processed_student_data.json'):
        print("❌ Error: Processed data files not found")
        print("Please ensure the data/processed/ folder contains the required files")
        sys.exit(1)
    
    print("🚀 Starting the dashboard...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🔐 Use the login credentials from README.md")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 40)
    
    # Run the Flask app
    try:
        from app_optimized import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Dashboard stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error starting dashboard: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
