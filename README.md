# 🔍 SEO Keyword Finder

> AI-Powered Low Competition Keyword Research Tool

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange.svg)](notebooks/seo_keyword_finder.ipynb)

A smart keyword research tool that scrapes Google, filters low-competition keywords, and uses AI to help you find ranking opportunities — for free!

## ⚡ Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/UsamaSarwar/seo-keyword-finder.git
cd seo-keyword-finder

# 2. Install the package
pip install -e .

# 3. Launch Jupyter Notebook
seo-keyword-finder --notebook

# Or run setup wizard
seo-keyword-finder --setup
```

## 📁 Project Structure

```
seo-keyword-finder/
├── src/seo_keyword_finder/    # 🐍 Core Python package
│   ├── __init__.py           # Package initialization
│   ├── keyword_scraper.py    # Google scraping logic
│   ├── keyword_analyzer.py   # AI-powered analysis
│   ├── utils.py              # Utility functions
│   └── cli.py                # Command line interface
├── notebooks/                # 📓 Jupyter notebooks
│   └── seo_keyword_finder.ipynb  # Main research notebook
├── tests/                    # 🧪 Test files
│   ├── setup.py              # Setup script
│   ├── test_setup.py          # System tests
│   └── test_basic.py          # Unit tests
├── docs/                     # 📚 Documentation
│   ├── README.md              # Detailed documentation
│   ├── QUICKSTART.md          # Quick start guide
│   └── TROUBLESHOOTING.md     # Troubleshooting guide
├── scripts/                  # 🔧 Utility scripts
│   ├── start.sh               # Quick start script
│   └── Makefile               # Development commands
├── data/                     # 📊 Sample data
│   └── sample_output.csv      # Example output
├── config/                   # ⚙️ Configuration files
│   └── .env.example           # Environment variables template
├── requirements.txt          # 📦 Dependencies
├── setup.py                  # Package setup (legacy)
└── pyproject.toml            # Modern package configuration
```

## 🚀 Features

✅ **Google Scraping** - Autocomplete, Related Searches, People Also Ask  
✅ **AI Analysis** - OpenAI integration for competition & intent analysis  
✅ **Smart Clustering** - Groups similar keywords by topic  
✅ **Visual Dashboard** - Interactive charts and graphs  
✅ **Export Options** - CSV, Excel, HTML reports  
✅ **Content Ideas** - Automatic generation based on keywords  
✅ **CLI Interface** - Command line tool for automation  
✅ **Jupyter Notebook** - Interactive research environment

## 📖 Documentation

- **[📚 Full Documentation](docs/README.md)** - Complete guide with examples
- **[⚡ Quick Start Guide](docs/QUICKSTART.md)** - Get running in 5 minutes
- **[🔧 Troubleshooting](docs/TROUBLESHOOTING.md)** - Common issues and solutions

## 🛠️ Development

```bash
# Install in development mode
pip install -e ".[dev]"

# Run tests
python -m pytest tests/

# Format code
black src/ tests/

# Run setup tests
python tests/test_setup.py
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Usama Sarwar**  
🌐 [usama.dev](https://www.usama.dev)  
📧 [contact@usama.dev](mailto:contact@usama.dev)  
📍 Faisalabad, Pakistan

---

⭐ **Star this repo if it helped you find those low-competition keywords!**
