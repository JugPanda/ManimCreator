#!/bin/bash
# Backend setup script

echo "Setting up Math Animation Platform Backend..."

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r backend/requirements.txt

echo "Backend setup complete!"
echo "To activate: source venv/bin/activate"
echo "To run: cd backend && python main.py"

