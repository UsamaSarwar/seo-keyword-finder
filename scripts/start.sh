#!/bin/bash

# SEO Keyword Finder - Quick Start Script
# This script helps you get started quickly

echo "🔍 SEO Keyword Finder - Quick Start"
echo "=================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not found. Please install pip first."
    exit 1
fi

# Install requirements
echo "📦 Installing requirements..."
pip3 install -r requirements.txt

# Run setup
echo "🔧 Running setup script..."
python3 setup.py

# Test the installation
echo "🧪 Testing installation..."
python3 test_setup.py

echo ""
echo "🎉 Setup complete!"
echo ""
echo "🚀 To get started:"
echo "1. Add your OpenAI API key to .env file"
echo "2. Run: jupyter notebook"
echo "3. Open seo_keyword_finder.ipynb"
echo ""
echo "📚 Need help? Check the README.md file"
