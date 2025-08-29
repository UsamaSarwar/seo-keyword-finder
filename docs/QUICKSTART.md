# 🚀 Quick Start Guide

Get up and running with SEO Keyword Finder in 5 minutes!

## ⚡ Super Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/UsamaSarwar/seo-keyword-finder.git
cd seo-keyword-finder

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start Jupyter Notebook
jupyter notebook

# 4. Open seo_keyword_finder.ipynb and start researching!
```

## 📋 What You Get

After setup, you'll have:

✅ **Complete keyword research tool**  
✅ **Web scraping from Google**  
✅ **AI-powered analysis** (with OpenAI key)  
✅ **Interactive visualizations**  
✅ **CSV/Excel export**  
✅ **Content idea generation**

## 🎯 First Time Setup

### Option 1: Automated Setup (Recommended)

```bash
# Make script executable and run
chmod +x start.sh
./start.sh
```

### Option 2: Manual Setup

```bash
# Install Python 3.8+ first, then:
pip3 install -r requirements.txt
python3 setup.py
python3 test_setup.py
jupyter notebook
```

### Option 3: Using Make

```bash
make setup    # Full setup
make test     # Test installation
make notebook # Start Jupyter
```

## 🔑 Optional: Add OpenAI API Key

For better keyword analysis, add your OpenAI API key:

1. Get key from: https://platform.openai.com/api-keys
2. Copy `.env.example` to `.env`
3. Add your key: `OPENAI_API_KEY=your_key_here`

## 🎯 Usage Example

1. Open `seo_keyword_finder.ipynb`
2. Change `BASE_KEYWORD = "your topic here"`
3. Run all cells (Cell → Run All)
4. Get your keyword research report!

## 📊 Sample Output

| Keyword                    | Competition | Intent        | Volume | Cluster            |
| -------------------------- | ----------- | ------------- | ------ | ------------------ |
| flutter ui tutorial        | 🟢 Low      | Informational | 1,200  | Flutter Learning   |
| best flutter widgets       | 🟡 Medium   | Commercial    | 2,400  | Flutter Components |
| how to create flutter apps | 🟢 Low      | Informational | 3,200  | App Development    |

## 🆘 Need Help?

- 📖 Read `TROUBLESHOOTING.md` for common issues
- 🧪 Run `python test_setup.py` to check your setup
- 📧 Contact: contact@usama.dev
- 🐛 Report issues on GitHub

## 💡 Pro Tips

- Start with **informational keywords** (how to, what is, tutorial)
- Focus on **3-5 word phrases** for lower competition
- Use **location + keyword** for local SEO
- Target **long-tail variations** of your main keyword
- Check **search intent** to match your content type

---

## 🎉 You're Ready!

Your keyword research tool is ready. Start finding those low-competition opportunities!

**Next:** Open Jupyter Notebook and start researching! 🚀
