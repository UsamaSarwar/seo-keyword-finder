"""
Basic tests for SEO Keyword Finder functionality
"""

import unittest
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

class TestBasicFunctionality(unittest.TestCase):
    """Test basic functionality"""
    
    def test_imports(self):
        """Test that all modules can be imported"""
        try:
            from seo_keyword_finder import KeywordAnalyzer, KeywordScraper
            from seo_keyword_finder.utils import quick_analysis
            self.assertTrue(True)
        except ImportError as e:
            self.fail(f"Import failed: {e}")
    
    def test_keyword_analysis(self):
        """Test basic keyword analysis"""
        try:
            from seo_keyword_finder.utils import quick_analysis
            
            test_keywords = ['python tutorial', 'learn python', 'python course']
            result = quick_analysis(test_keywords, 'python programming')
            
            self.assertIsNotNone(result)
            self.assertGreater(len(result), 0)
            
        except Exception as e:
            self.fail(f"Keyword analysis failed: {e}")
    
    def test_analyzer_creation(self):
        """Test analyzer can be created"""
        try:
            from seo_keyword_finder import KeywordAnalyzer
            
            analyzer = KeywordAnalyzer()
            self.assertIsNotNone(analyzer)
            
        except Exception as e:
            self.fail(f"Analyzer creation failed: {e}")

if __name__ == '__main__':
    unittest.main()
