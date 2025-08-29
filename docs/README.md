# 🔍 SEO Keyword Finder — AI-Powered Low Competition Keyword Research Tool

> A Jupyter Notebook tool that scrapes Google, filters low-competition keywords, and uses LLMs to help you find ranking opportunities — for free!

---

## 📌 Overview

**SEO Keyword Finder** is a smart Python-based keyword research tool that helps you discover **low-competition**, **high-intent**, and **long-tail** keywords without using paid tools like Ahrefs, Ubersuggest, or SEMrush.

It works directly in **Jupyter Notebook**, so no need to install or build heavy apps. Ideal for:

* SEO specialists
* Bloggers, YouTubers & affiliate marketers
* Freelancers & niche site builders
* Small businesses
* Growth hackers

---

## ⚙️ Features

📅 Scrapes **Google Autocomplete**, **People Also Ask**, and **Related Searches**
📊 Uses **LLMs** (ChatGPT or Open-Source models) to rank keywords by competition & intent
🛀 Clusters keywords by topic using AI
🖊️ Generates **content ideas** based on keyword clusters
📂 Exports clean **CSV/Excel reports**
📃 Simple, beginner-friendly **Notebook UI**
💪 Optionally supports **Streamlit Web UI** (coming soon)

---

## 🧠 How It Works

1. **Input a topic or keyword** (e.g., `flutter ui`, `digital marketing for dentists`, `weight loss for busy moms`)
2. Script scrapes Google search results and suggestions
3. Uses AI to:

   * Group similar queries
   * Analyze intent (Informational / Commercial / Navigational)
   * Estimate difficulty and suggest long-tail versions
4. Final report is displayed and saved for download

---

## 💽 UI Preview

Here’s how the notebook UI looks:

```
[Input Cell] ➔ Type your keyword
[Run Button] ➔ Starts scraping and AI processing
[Output Table] ➔ Keywords + Difficulty + Intent + Group
[Download Button] ➔ Get CSV report
```

| Keyword                        | Intent        | Competition | Cluster         |
| ------------------------------ | ------------- | ----------- | --------------- |
| best flutter ui libraries      | Informational | Low         | Flutter UI      |
| flutter login page design      | Commercial    | Low         | Flutter UI      |
| flutter firebase chat app      | Informational | Medium      | Firebase Chat   |
| build flutter app without code | Commercial    | Low         | No-code Flutter |

---

## 📦 Installation

1. **Clone the repo:**

```bash
git clone https://github.com/yourusername/seo-keyword-finder.git
cd seo-keyword-finder
```

2. **Create a virtual environment (optional but recommended):**

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Launch the notebook:**

```bash
jupyter notebook
```

---

## 📋 Requirements

* Python 3.8+
* Jupyter Notebook
* OpenAI API key *(if using GPT-3.5/4)*
* Optional: SerpAPI or similar for scraping support (or custom BeautifulSoup version)

---

## 📁 File Structure

```
seo-keyword-finder/
🗂️ seo_keyword_finder.ipynb   # Main Notebook
🗂️ keyword_scraper.py         # Google scraping logic
🗂️ keyword_analyzer.py        # LLM-based analysis
🗂️ utils.py                   # Helper functions
🗂️ requirements.txt           # All dependencies
🗂️ README.md                  # Project overview
🗂️ sample_output.csv          # Demo report
```

---

## 🧰 Sample Topics to Try

* `freelance jobs in canada`
* `ai tools for students`
* `keto diet for men`
* `flutter ecommerce templates`
* `seo for real estate agents`

---

## 🔐 OpenAI Key Setup

To use the LLM features, you’ll need an API key.

```bash
export OPENAI_API_KEY=your_key_here
```

Or in notebook:

```python
import os
os.environ["OPENAI_API_KEY"] = "your_key_here"
```

*You can switch to local models later (e.g., LLaMA2, Mistral) if privacy or cost is a concern.*

---

## 📄 Export Options

* 📁 CSV with full keyword report
* 🗞️ Markdown summary of clusters
* 🖥️ Coming soon: HTML one-click report

---

## 🚀 Future Plans

* [ ] Add Streamlit web UI version
* [ ] Integration with Google Sheets export
* [ ] Support for multiple search engines
* [ ] Chrome extension for live keyword extraction
* [ ] Offline local LLM option (for privacy-first users)

---

## 🤝 Contributing

Want to add features or fix bugs? You're welcome!

1. Fork the repo
2. Create your feature branch: `git checkout -b feature/awesome`
3. Commit your changes: `git commit -m 'Add something cool'`
4. Push and open a pull request

---

## 🧑‍💻 Created By

**Usama Sarwar**
App Developer • Cybersecurity Enthusiast • Freelancer
🌐 [www.usama.dev](https://www.usama.dev)
📬 [contact@usama.dev](mailto:contact@usama.dev)
📍 Faisalabad, Pakistan

---

## ⭐️ Give a Star

If you find this tool useful, please ⭐️ this repo. It helps others discover it too!
