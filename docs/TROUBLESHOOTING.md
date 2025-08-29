# 🔧 Troubleshooting Guide

This guide helps you resolve common issues with the SEO Keyword Finder.

## 🚀 Quick Setup

If you're having issues, try this first:

```bash
# 1. Clone and navigate
git clone https://github.com/UsamaSarwar/seo-keyword-finder.git
cd seo-keyword-finder

# 2. Quick setup (macOS/Linux)
./start.sh

# 3. Or manual setup
pip install -r requirements.txt
python setup.py
python test_setup.py
```

---

## 🐛 Common Issues

### 1. Import Errors

**Problem:** `ModuleNotFoundError: No module named 'xyz'`

**Solutions:**

```bash
# Install missing packages
pip install -r requirements.txt

# Or install specific package
pip install package_name

# Check what's installed
pip list
```

### 2. Chrome Driver Issues

**Problem:** `WebDriverException: chromedriver executable needs to be in PATH`

**Solutions:**

```bash
# Install webdriver-manager (should be automatic)
pip install webdriver-manager

# Manual Chrome driver setup (macOS)
brew install chromedriver

# Manual Chrome driver setup (Linux)
sudo apt-get install chromium-chromedriver

# Set HEADLESS_BROWSER = True in config to avoid GUI issues
```

### 3. OpenAI API Issues

**Problem:** `openai.error.AuthenticationError`

**Solutions:**

1. Get API key from https://platform.openai.com/api-keys
2. Add to `.env` file:
   ```
   OPENAI_API_KEY=your_actual_key_here
   ```
3. Or set environment variable:
   ```bash
   export OPENAI_API_KEY=your_key_here
   ```
4. Restart Jupyter after setting key

### 4. Scraping Blocked/Rate Limited

**Problem:** Google blocks requests or returns no results

**Solutions:**

- Use `HEADLESS_BROWSER = False` to see what's happening
- Add delays between requests
- Use VPN if blocked by IP
- Set `USE_AI_ANALYSIS = False` and work with sample data
- Try different keywords (avoid very competitive ones)

### 5. Jupyter Notebook Issues

**Problem:** Notebook won't start or cells won't run

**Solutions:**

```bash
# Reinstall Jupyter
pip uninstall jupyter
pip install jupyter

# Start with specific port
jupyter notebook --port=8888

# Clear notebook output
jupyter nbconvert --clear-output seo_keyword_finder.ipynb

# Reset notebook state
jupyter notebook --reset
```

### 6. Memory/Performance Issues

**Problem:** Script runs slowly or crashes

**Solutions:**

- Reduce `MAX_KEYWORDS_TO_SCRAPE` in config
- Set `HEADLESS_BROWSER = True`
- Close other applications
- Use `USE_AI_ANALYSIS = False` for faster processing
- Process keywords in smaller batches

---

## 🖥️ Platform-Specific Issues

### macOS

```bash
# Install Xcode Command Line Tools if needed
xcode-select --install

# Install Homebrew packages
brew install python3
brew install chromedriver

# Permission issues
chmod +x start.sh
```

### Windows

```powershell
# Install Python from python.org
# Install Chrome browser
# Use Command Prompt or PowerShell as Administrator

# Install requirements
pip install -r requirements.txt

# Run setup
python setup.py
```

### Linux (Ubuntu/Debian)

```bash
# Install dependencies
sudo apt update
sudo apt install python3 python3-pip chromium-browser chromium-chromedriver

# Install requirements
pip3 install -r requirements.txt

# Fix Chrome driver path
export PATH=$PATH:/usr/lib/chromium-browser/
```

---

## 🔍 Debugging Steps

### 1. Check Python Environment

```bash
# Check Python version (need 3.8+)
python --version
python3 --version

# Check pip
pip --version
pip3 --version

# Check installed packages
pip list | grep -E "(requests|beautifulsoup4|selenium|pandas)"
```

### 2. Test Components Individually

```python
# Test basic imports
python3 -c "import requests, bs4, pandas; print('Core modules OK')"

# Test scraper (without browser)
python3 -c "from keyword_scraper import KeywordScraper; print('Scraper OK')"

# Test analyzer
python3 -c "from keyword_analyzer import KeywordAnalyzer; print('Analyzer OK')"

# Test utils
python3 -c "from utils import quick_analysis; print('Utils OK')"
```

### 3. Run Diagnostic Script

```bash
# Full diagnostic
python test_setup.py

# Quick test
python -c "from utils import quick_analysis; quick_analysis(['test keyword'], 'test')"
```

---

## ⚡ Performance Optimization

### For Faster Scraping:

```python
# In notebook config
HEADLESS_BROWSER = True
MAX_KEYWORDS_TO_SCRAPE = 25
USE_AI_ANALYSIS = False  # Use simple analysis
```

### For Better Accuracy:

```python
# In notebook config
USE_AI_ANALYSIS = True
OPENAI_API_KEY = "your_key"  # Add real API key
MAX_KEYWORDS_TO_SCRAPE = 100
```

### For Testing/Development:

```python
# Use sample data
all_keywords = [
    "your keyword tutorial",
    "best your keyword tools",
    "how to learn your keyword"
]
```

---

## 🔧 Environment Setup

### Virtual Environment (Recommended)

```bash
# Create virtual environment
python3 -m venv venv

# Activate (macOS/Linux)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install requirements
pip install -r requirements.txt

# Deactivate when done
deactivate
```

### Alternative: Conda

```bash
# Create conda environment
conda create -n seo-keywords python=3.9

# Activate
conda activate seo-keywords

# Install packages
pip install -r requirements.txt

# Or use conda
conda install pandas numpy matplotlib seaborn
pip install openai selenium beautifulsoup4
```

---

## 📞 Getting Help

### Check These First:

1. ✅ Run `python test_setup.py`
2. ✅ Check your Python version is 3.8+
3. ✅ Verify all requirements are installed
4. ✅ Ensure Chrome browser is installed
5. ✅ Check your OpenAI API key (if using AI)

### Still Having Issues?

**Create a GitHub Issue with:**

- Your operating system
- Python version (`python --version`)
- Error message (full traceback)
- What you were trying to do
- Output of `pip list`

**Or Contact:**

- 📧 Email: contact@usama.dev
- 🌐 Website: https://www.usama.dev
- 💬 Include "SEO Keyword Finder" in subject

---

## 🎯 Quick Tests

### Test 1: Basic Functionality

```python
from utils import quick_analysis
result = quick_analysis(['python tutorial', 'learn python'], 'python')
print("✅ Basic test passed!" if not result.empty else "❌ Test failed")
```

### Test 2: Scraping (may fail, that's OK)

```python
from keyword_scraper import scrape_keywords
try:
    results = scrape_keywords('test keyword', headless=True)
    print(f"✅ Scraping works - found {sum(len(k) for k in results.values())} keywords")
except Exception as e:
    print(f"⚠️ Scraping failed (expected): {e}")
```

### Test 3: AI Analysis (needs API key)

```python
import os
from keyword_analyzer import KeywordAnalyzer

if os.getenv('OPENAI_API_KEY'):
    analyzer = KeywordAnalyzer()
    print("✅ AI analysis available")
else:
    print("⚠️ No OpenAI API key - using simple analysis")
```

---

## 💡 Tips for Success

1. **Start Simple:** Use the sample data first to make sure everything works
2. **Add API Key:** Get better results with OpenAI API key
3. **Be Patient:** Web scraping takes time, don't rush it
4. **Check Rate Limits:** Don't scrape too aggressively
5. **Use Low Competition:** Focus on long-tail, specific keywords
6. **Regular Updates:** Re-run analysis monthly for fresh opportunities

---

_If this guide helped you, please ⭐ star the repository!_
