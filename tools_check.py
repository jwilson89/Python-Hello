#!/usr/bin/env python3
"""
tools_check.py
Checks Python version, pip availability, and interpreter path.
"""

import sys
import shutil

def main():
    """Print Python version, pip availability, and interpreter path."""
    # Print Python version
    print(f"Python version: {sys.version}")
    print(f"Python version info: {sys.version_info}")
    
    # Check if pip is available
    pip_path = shutil.which("pip")
    pip3_path = shutil.which("pip3")
    
    if pip_path:
        print(f"pip is available at: {pip_path}")
    elif pip3_path:
        print(f"pip3 is available at: {pip3_path}")
    else:
        print("pip is NOT available in PATH")
    
    # Print interpreter path
    print(f"Python interpreter path: {sys.executable}")

if __name__ == "__main__":
    main()