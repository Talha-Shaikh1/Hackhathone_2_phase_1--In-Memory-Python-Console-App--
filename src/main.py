#!/usr/bin/env python3
"""
Main entry point for the Todo Console Application.
"""
import sys
import os
# Add the project root to the Python path so we can import modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.cli.menu import TodoMenu


def main():
    """Main application entry point."""
    print("Welcome to the Todo Console Application!")
    print("Initializing application...")

    # Create and run the menu interface
    menu = TodoMenu()
    menu.run()


if __name__ == "__main__":
    main()