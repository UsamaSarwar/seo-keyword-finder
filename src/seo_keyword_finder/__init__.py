"""
SEO Keyword Finder - AI-Powered Low Competition Keyword Research Tool

A smart keyword research tool that scrapes Google, filters low-competition keywords, 
and uses AI to help you find ranking opportunities — for free!

Author: Usama Sarwar
Website: https://www.usama.dev
Email: contact@usama.dev
"""

__version__ = "1.0.0"
__author__ = "Usama Sarwar"
__email__ = "contact@usama.dev"

from .keyword_scraper import KeywordScraper, scrape_keywords
from .keyword_analyzer import KeywordAnalyzer, analyze_keywords
from .utils import (
    quick_analysis, display_results_table, create_competition_chart,
    create_interactive_dashboard, export_to_csv, export_to_excel,
    generate_content_ideas, print_summary_stats, flatten_keyword_dict
)

__all__ = [
    'KeywordScraper',
    'scrape_keywords', 
    'KeywordAnalyzer',
    'analyze_keywords',
    'quick_analysis',
    'display_results_table',
    'create_competition_chart',
    'create_interactive_dashboard',
    'export_to_csv',
    'export_to_excel',
    'generate_content_ideas',
    'print_summary_stats',
    'flatten_keyword_dict'
]
