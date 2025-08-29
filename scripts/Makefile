# Makefile for SEO Keyword Finder

.PHONY: help install test notebook clean setup

help: ## Show this help message
	@echo "🔍 SEO Keyword Finder - Available Commands"
	@echo "=========================================="
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

setup: ## Run full setup (install + test)
	@echo "🚀 Running full setup..."
	python3 setup.py
	python3 test_setup.py

install: ## Install requirements
	@echo "📦 Installing requirements..."
	pip3 install --upgrade pip
	pip3 install -r requirements.txt

test: ## Run tests
	@echo "🧪 Running tests..."
	python3 test_setup.py

notebook: ## Start Jupyter Notebook
	@echo "📓 Starting Jupyter Notebook..."
	jupyter notebook

quick-test: ## Quick functionality test
	@echo "⚡ Quick test..."
	python3 -c "from utils import quick_analysis; print('✅ Basic functionality working')"

clean: ## Clean temporary files
	@echo "🧹 Cleaning temporary files..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -name ".DS_Store" -delete
	rm -f *.csv *.xlsx *.html

demo: ## Run a quick demo
	@echo "🎯 Running demo..."
	python3 -c "from utils import quick_analysis; quick_analysis(['python tutorial', 'best python course', 'how to learn python'], 'python programming')"

check-deps: ## Check if all dependencies are installed
	@echo "📋 Checking dependencies..."
	python3 -c "import requests, bs4, pandas; print('✅ Core dependencies OK')"

update: ## Update all packages
	@echo "🔄 Updating packages..."
	pip3 install --upgrade -r requirements.txt

doctor: ## Run full health check
	@echo "🏥 Running health check..."
	python3 setup.py
	python3 test_setup.py
	@echo "🎉 Health check complete!"
