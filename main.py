#!/usr/bin/env python3
"""
Tech Updates - Real-time News & Laws Application
A PyQt5 GUI application that fetches real-time tech news, world news, 
economics, Indian finance updates, and Indian laws from various RSS feeds
and legal sources. All data is stored locally in SQLite database.
"""

import sys
import os

# Ensure we can import from the current directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui_main import run_app

if __name__ == "__main__":
    print("=" * 60)
    print("  TECH UPDATES - Real-time News & Laws")
    print("  Starting application...")
    print("  Database: tech_updates.db")
    print("  GUI: PyQt5")
    print("=" * 60)
    run_app()