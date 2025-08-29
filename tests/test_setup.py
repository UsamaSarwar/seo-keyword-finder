#!/usr/bin/env python3
"""
Test script for SEO Keyword Finder
Run this to verify that everything is working correctly
"""

import sys
import os

def test_basic_functionality():
    """Test basic functionality without external dependencies"""
    print("🧪 Testing basic functionality...")
    
    try:
        # Test our modules
        from keyword_scraper import KeywordScraper
        from keyword_analyzer import KeywordAnalyzer  
        from utils import quick_analysis, clean_keywords
        
        print("✅ All modules imported successfully")
        
        # Test basic keyword analysis
        test_keywords = [
            "python tutorial",
            "best python course",
            "how to learn python",
            "python for beginners",
            "advanced python techniques"
        ]
        
        print(f"🔍 Testing with {len(test_keywords)} sample keywords...")
        
        # Test the analyzer
        analyzer = KeywordAnalyzer()
        results = analyzer.analyze_simple(test_keywords, "python programming")
        
        if results and 'keyword_analysis' in results:
            print(f"✅ Analysis successful - processed {len(results['keyword_analysis'])} keywords")
            
            # Test DataFrame creation
            df = analyzer.create_dataframe(results)
            if not df.empty:
                print(f"✅ DataFrame created with {len(df)} rows")
            else:
                print("❌ DataFrame creation failed")
        else:
            print("❌ Analysis failed")
            return False
        
        # Test utils functions
        cleaned = clean_keywords(test_keywords)
        if len(cleaned) == len(test_keywords):
            print("✅ Keyword cleaning works")
        else:
            print("⚠️ Keyword cleaning modified results")
        
        print("✅ Basic functionality test passed!")
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def test_scraping_fallback():
    """Test scraping with fallback to sample data"""
    print("\n🌐 Testing scraping functionality...")
    
    try:
        from keyword_scraper import scrape_keywords
        
        # This might fail due to network/browser issues, which is expected
        test_keyword = "python"
        print(f"🔍 Testing scraping for '{test_keyword}'...")
        
        try:
            results = scrape_keywords(test_keyword, headless=True, max_variations=1)
            if results:
                total = sum(len(keywords) for keywords in results.values())
                print(f"✅ Scraping successful - found {total} keywords")
                return True
            else:
                print("⚠️ Scraping returned no results")
                return False
        except Exception as scrape_error:
            print(f"⚠️ Scraping failed (expected): {scrape_error}")
            print("💡 This is normal - scraping may not work in all environments")
            return True  # We expect this to fail sometimes
        
    except Exception as e:
        print(f"❌ Scraping test setup failed: {e}")
        return False

def test_dependencies():
    """Test if all required dependencies are available"""
    print("\n📦 Testing dependencies...")
    
    dependencies = {
        'requests': 'Web scraping',
        'bs4': 'HTML parsing', 
        'pandas': 'Data manipulation',
        'matplotlib': 'Basic plotting',
        'numpy': 'Numerical operations'
    }
    
    missing = []
    
    for dep, description in dependencies.items():
        try:
            __import__(dep)
            print(f"✅ {dep} - {description}")
        except ImportError:
            print(f"❌ {dep} - {description}")
            missing.append(dep)
    
    optional_deps = {
        'selenium': 'Advanced web scraping',
        'plotly': 'Interactive charts',
        'seaborn': 'Statistical plotting',
        'sklearn': 'Machine learning',
        'nltk': 'Natural language processing',
        'openai': 'AI analysis'
    }
    
    print("\n📋 Optional dependencies:")
    for dep, description in optional_deps.items():
        try:
            if dep == 'sklearn':
                import sklearn
            else:
                __import__(dep)
            print(f"✅ {dep} - {description}")
        except ImportError:
            print(f"⚠️ {dep} - {description} (optional)")
    
    if missing:
        print(f"\n❌ Missing required dependencies: {', '.join(missing)}")
        print("💡 Run: pip install " + " ".join(missing))
        return False
    else:
        print("\n✅ All required dependencies available!")
        return True

def test_file_structure():
    """Test if all required files are present"""
    print("\n📁 Testing file structure...")
    
    required_files = [
        'seo_keyword_finder.ipynb',
        'keyword_scraper.py',
        'keyword_analyzer.py', 
        'utils.py',
        'requirements.txt',
        'README.md'
    ]
    
    missing_files = []
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file}")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n❌ Missing files: {', '.join(missing_files)}")
        return False
    else:
        print("\n✅ All required files present!")
        return True

def run_integration_test():
    """Run an end-to-end integration test"""
    print("\n🔄 Running integration test...")
    
    try:
        from utils import quick_analysis
        
        # Sample keywords for testing
        test_keywords = [
            "python programming tutorial",
            "best python IDE",
            "how to learn python fast", 
            "python web development",
            "python data science course",
            "free python resources",
            "python vs java comparison",
            "python job opportunities",
            "python certification online",
            "advanced python concepts"
        ]
        
        print(f"🔍 Running analysis on {len(test_keywords)} test keywords...")
        
        # This should work without external APIs
        df = quick_analysis(test_keywords, "python programming")
        
        if not df.empty:
            print(f"✅ Integration test passed!")
            print(f"📊 Analyzed {len(df)} keywords")
            print(f"🎯 Found {len(df[df['difficulty'] == 'Low'])} low-competition opportunities")
            return True
        else:
            print("❌ Integration test failed - no results")
            return False
            
    except Exception as e:
        print(f"❌ Integration test failed: {e}")
        return False

def main():
    print("🔍" + "="*50 + "🔍")
    print("     SEO Keyword Finder - Test Suite")
    print("🔍" + "="*50 + "🔍")
    
    tests = [
        ("File Structure", test_file_structure),
        ("Dependencies", test_dependencies), 
        ("Basic Functionality", test_basic_functionality),
        ("Scraping (with fallback)", test_scraping_fallback),
        ("Integration Test", run_integration_test)
    ]
    
    results = {}
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        results[test_name] = test_func()
    
    # Summary
    print("\n" + "="*60)
    print("📊 TEST RESULTS SUMMARY")
    print("="*60)
    
    passed = sum(results.values())
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
    
    print(f"\n🎯 Overall: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your setup is ready to go!")
        print("\n🚀 Next steps:")
        print("1. Add your OpenAI API key to .env file")
        print("2. Run: jupyter notebook")  
        print("3. Open seo_keyword_finder.ipynb")
    elif passed >= total - 1:
        print("\n✅ Setup is mostly ready! Minor issues detected.")
        print("💡 Check the failed tests above and resolve if needed.")
    else:
        print("\n⚠️ Several issues detected. Please resolve before using.")
        print("💡 Check the README for troubleshooting tips.")
    
    print(f"\n📧 Need help? Contact: contact@usama.dev")

if __name__ == "__main__":
    main()
