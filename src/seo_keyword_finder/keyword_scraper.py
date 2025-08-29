import requests
from bs4 import BeautifulSoup
import time
import random
from urllib.parse import quote_plus
import json
from typing import List, Dict, Set
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import warnings
warnings.filterwarnings('ignore')

class KeywordScraper:
    def __init__(self, headless=True, delay_range=(1, 3)):
        self.delay_range = delay_range
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        
        # Setup Chrome driver for dynamic content
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument(f"--user-agent={self.headers['User-Agent']}")
        
        try:
            self.driver = webdriver.Chrome(
                service=webdriver.chrome.service.Service(ChromeDriverManager().install()),
                options=chrome_options
            )
        except Exception as e:
            print(f"Warning: Could not initialize Chrome driver: {e}")
            self.driver = None
    
    def _random_delay(self):
        """Add random delay to avoid being blocked"""
        time.sleep(random.uniform(*self.delay_range))
    
    def get_google_autocomplete(self, keyword: str) -> List[str]:
        """Scrape Google autocomplete suggestions"""
        suggestions = []
        try:
            url = f"http://suggestqueries.google.com/complete/search?client=firefox&q={quote_plus(keyword)}"
            response = self.session.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if len(data) > 1:
                    suggestions = [suggestion for suggestion in data[1] if suggestion.lower() != keyword.lower()]
        except Exception as e:
            print(f"Error getting autocomplete for '{keyword}': {e}")
        
        self._random_delay()
        return suggestions
    
    def get_related_searches(self, keyword: str) -> List[str]:
        """Scrape Google related searches from bottom of SERP"""
        related_searches = []
        try:
            search_url = f"https://www.google.com/search?q={quote_plus(keyword)}"
            response = self.session.get(search_url, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Look for related searches section
                related_divs = soup.find_all('div', {'data-ved': True})
                for div in related_divs:
                    links = div.find_all('a')
                    for link in links:
                        text = link.get_text(strip=True)
                        if text and len(text.split()) > 1 and text.lower() != keyword.lower():
                            related_searches.append(text)
                
                # Alternative selector for related searches
                related_elements = soup.select('div[data-sokoban-container] a')
                for element in related_elements:
                    text = element.get_text(strip=True)
                    if text and len(text.split()) > 1 and text.lower() != keyword.lower():
                        related_searches.append(text)
                        
        except Exception as e:
            print(f"Error getting related searches for '{keyword}': {e}")
        
        self._random_delay()
        return list(set(related_searches))  # Remove duplicates
    
    def get_people_also_ask(self, keyword: str) -> List[str]:
        """Scrape People Also Ask questions"""
        paa_questions = []
        
        if not self.driver:
            print("Chrome driver not available, skipping People Also Ask")
            return paa_questions
            
        try:
            search_url = f"https://www.google.com/search?q={quote_plus(keyword)}"
            self.driver.get(search_url)
            
            # Wait for page to load
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            # Look for People Also Ask section
            paa_selectors = [
                'div[data-initq]',  # Common PAA selector
                'div[jscontroller="yKMJR"]',  # Alternative selector
                'div[role="button"][data-ved]'  # Another alternative
            ]
            
            for selector in paa_selectors:
                try:
                    elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                    for element in elements:
                        text = element.text.strip()
                        if text and '?' in text and len(text.split()) > 2:
                            paa_questions.append(text)
                except:
                    continue
            
            # Try to expand some PAA questions to get more
            try:
                paa_buttons = self.driver.find_elements(By.CSS_SELECTOR, 'div[data-initq] > div')
                for i, button in enumerate(paa_buttons[:3]):  # Click first 3
                    try:
                        button.click()
                        time.sleep(1)
                    except:
                        continue
                
                # Get expanded questions
                time.sleep(2)
                elements = self.driver.find_elements(By.CSS_SELECTOR, 'div[data-initq]')
                for element in elements:
                    text = element.text.strip()
                    if text and '?' in text and len(text.split()) > 2:
                        paa_questions.append(text)
            except:
                pass
                
        except Exception as e:
            print(f"Error getting People Also Ask for '{keyword}': {e}")
        
        self._random_delay()
        return list(set(paa_questions))  # Remove duplicates
    
    def get_search_results_titles(self, keyword: str, max_results: int = 20) -> List[str]:
        """Get titles from Google search results"""
        titles = []
        try:
            search_url = f"https://www.google.com/search?q={quote_plus(keyword)}&num={max_results}"
            response = self.session.get(search_url, timeout=10)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                
                # Common selectors for search result titles
                title_selectors = [
                    'h3',
                    'a h3',
                    'div[data-ved] h3',
                    '.LC20lb',
                    '.DKV0Md'
                ]
                
                for selector in title_selectors:
                    elements = soup.select(selector)
                    for element in elements:
                        title = element.get_text(strip=True)
                        if title and len(title.split()) > 2:
                            titles.append(title)
                
        except Exception as e:
            print(f"Error getting search result titles for '{keyword}': {e}")
        
        self._random_delay()
        return list(set(titles))  # Remove duplicates
    
    def extract_keywords_from_text(self, text_list: List[str], base_keyword: str) -> Set[str]:
        """Extract potential keywords from scraped text"""
        keywords = set()
        base_words = set(base_keyword.lower().split())
        
        for text in text_list:
            words = text.lower().split()
            
            # Look for phrases that contain base keyword words
            if any(word in base_words for word in words):
                # Extract 2-5 word phrases
                for i in range(len(words)):
                    for j in range(i + 2, min(i + 6, len(words) + 1)):
                        phrase = ' '.join(words[i:j])
                        if len(phrase) > 10 and any(word in base_words for word in phrase.split()):
                            keywords.add(phrase)
        
        return keywords
    
    def scrape_all_keywords(self, base_keyword: str, max_variations: int = 5) -> Dict[str, List[str]]:
        """Comprehensive keyword scraping from multiple sources"""
        print(f"🔍 Starting comprehensive scraping for: '{base_keyword}'")
        
        all_keywords = {
            'autocomplete': [],
            'related_searches': [],
            'people_also_ask': [],
            'search_titles': [],
            'extracted_keywords': []
        }
        
        # 1. Get autocomplete suggestions
        print("📝 Getting autocomplete suggestions...")
        autocomplete = self.get_google_autocomplete(base_keyword)
        all_keywords['autocomplete'] = autocomplete
        
        # 2. Get related searches
        print("🔗 Getting related searches...")
        related = self.get_related_searches(base_keyword)
        all_keywords['related_searches'] = related
        
        # 3. Get People Also Ask
        print("❓ Getting People Also Ask questions...")
        paa = self.get_people_also_ask(base_keyword)
        all_keywords['people_also_ask'] = paa
        
        # 4. Get search result titles
        print("📊 Getting search result titles...")
        titles = self.get_search_results_titles(base_keyword)
        all_keywords['search_titles'] = titles
        
        # 5. Create variations of base keyword and scrape those too
        print("🔄 Getting variations...")
        variations = [
            f"best {base_keyword}",
            f"{base_keyword} tutorial",
            f"{base_keyword} guide",
            f"how to {base_keyword}",
            f"{base_keyword} tips"
        ]
        
        for i, variation in enumerate(variations[:max_variations]):
            print(f"   Processing variation {i+1}/{max_variations}: {variation}")
            var_autocomplete = self.get_google_autocomplete(variation)
            all_keywords['autocomplete'].extend(var_autocomplete)
            
            if i < 2:  # Limit related searches to avoid being blocked
                var_related = self.get_related_searches(variation)
                all_keywords['related_searches'].extend(var_related)
        
        # 6. Extract additional keywords from all collected text
        all_text = (all_keywords['autocomplete'] + 
                   all_keywords['related_searches'] + 
                   all_keywords['people_also_ask'] + 
                   all_keywords['search_titles'])
        
        extracted = self.extract_keywords_from_text(all_text, base_keyword)
        all_keywords['extracted_keywords'] = list(extracted)
        
        # Remove duplicates and clean up
        for category in all_keywords:
            all_keywords[category] = list(set(all_keywords[category]))
            all_keywords[category] = [kw for kw in all_keywords[category] if len(kw.strip()) > 3]
        
        total_keywords = sum(len(keywords) for keywords in all_keywords.values())
        print(f"✅ Scraping complete! Found {total_keywords} total keywords")
        
        return all_keywords
    
    def close(self):
        """Clean up resources"""
        if self.driver:
            self.driver.quit()
        if hasattr(self, 'session'):
            self.session.close()
    
    def __del__(self):
        """Destructor to ensure cleanup"""
        try:
            self.close()
        except:
            pass

# Utility function for easy usage
def scrape_keywords(keyword: str, headless: bool = True, max_variations: int = 3) -> Dict[str, List[str]]:
    """Convenience function to scrape keywords"""
    scraper = KeywordScraper(headless=headless)
    try:
        results = scraper.scrape_all_keywords(keyword, max_variations)
        return results
    finally:
        scraper.close()

if __name__ == "__main__":
    # Test the scraper
    test_keyword = "flutter ui"
    results = scrape_keywords(test_keyword)
    
    print(f"\n🎯 Results for '{test_keyword}':")
    for category, keywords in results.items():
        print(f"\n{category.upper()} ({len(keywords)} keywords):")
        for kw in keywords[:5]:  # Show first 5
            print(f"  - {kw}")
        if len(keywords) > 5:
            print(f"  ... and {len(keywords) - 5} more")
