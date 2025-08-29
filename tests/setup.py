#!/usr/bin/env python3
"""
Setup script for SEO Keyword Finder
This script helps users get started quickly with the project
"""

import os
import sys
import subprocess
import platform

def print_banner():
    print("🔍" + "="*60 + "🔍")
    print("    SEO Keyword Finder - Setup Script")
    print("    AI-Powered Low Competition Keyword Research Tool")
    print("🔍" + "="*60 + "🔍")
    print()

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ is required. Current version:", 
              f"{version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def install_requirements():
    """Install required packages"""
    print("\n📦 Installing required packages...")
    
    try:
        # Upgrade pip first
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
        
        # Install requirements
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Installation failed: {e}")
        print("💡 Try installing packages manually:")
        print("   pip install -r requirements.txt")
        return False

def setup_environment():
    """Setup environment file"""
    print("\n🔧 Setting up environment...")
    
    env_file = ".env"
    env_example = ".env.example"
    
    if not os.path.exists(env_file):
        if os.path.exists(env_example):
            # Copy example to .env
            with open(env_example, 'r') as f:
                content = f.read()
            with open(env_file, 'w') as f:
                f.write(content)
            print(f"✅ Created {env_file} from example")
        else:
            # Create basic .env file
            with open(env_file, 'w') as f:
                f.write("# OpenAI API Key\nOPENAI_API_KEY=your_openai_api_key_here\n")
            print(f"✅ Created basic {env_file}")
    else:
        print(f"✅ {env_file} already exists")

def check_jupyter():
    """Check if Jupyter is installed and working"""
    print("\n📓 Checking Jupyter Notebook...")
    
    try:
        result = subprocess.run([sys.executable, "-c", "import jupyter"], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ Jupyter Notebook is installed")
            return True
        else:
            print("❌ Jupyter Notebook not found")
            return False
    except:
        print("❌ Error checking Jupyter Notebook")
        return False

def download_nltk_data():
    """Download required NLTK data"""
    print("\n🔤 Setting up NLTK data...")
    
    try:
        import nltk
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        print("✅ NLTK data downloaded successfully")
        return True
    except Exception as e:
        print(f"⚠️ NLTK setup warning: {e}")
        return False

def test_imports():
    """Test if all required modules can be imported"""
    print("\n🧪 Testing imports...")
    
    required_modules = [
        'requests', 'beautifulsoup4', 'selenium', 'pandas', 
        'numpy', 'matplotlib', 'seaborn', 'plotly', 
        'sklearn', 'nltk', 'openai'
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            if module == 'beautifulsoup4':
                __import__('bs4')
            elif module == 'sklearn':
                __import__('sklearn')
            else:
                __import__(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n⚠️ Failed imports: {', '.join(failed_imports)}")
        print("💡 Try: pip install " + " ".join(failed_imports))
        return False
    
    print("✅ All imports successful!")
    return True

def setup_chrome_driver():
    """Check and setup Chrome driver for web scraping"""
    print("\n🌐 Checking Chrome driver...")
    
    try:
        from selenium import webdriver
        from webdriver_manager.chrome import ChromeDriverManager
        
        # This will download Chrome driver if needed
        driver_path = ChromeDriverManager().install()
        print(f"✅ Chrome driver ready at: {driver_path}")
        return True
    except Exception as e:
        print(f"⚠️ Chrome driver setup warning: {e}")
        print("💡 Web scraping may not work properly")
        return False

def create_sample_config():
    """Create a sample configuration for testing"""
    config_content = '''# Sample configuration for testing
BASE_KEYWORD = "python tutorial"  # Change this to your target keyword
OPENAI_API_KEY = ""  # Add your OpenAI API key here
USE_AI_ANALYSIS = True  # Set to False for simple analysis
HEADLESS_BROWSER = True  # Set to False to see browser window
'''
    
    with open('config_sample.py', 'w') as f:
        f.write(config_content)
    
    print("✅ Created config_sample.py")

def main():
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n⚠️ Installation had issues, but continuing...")
    
    # Setup environment
    setup_environment()
    
    # Check Jupyter
    jupyter_ok = check_jupyter()
    
    # Download NLTK data
    download_nltk_data()
    
    # Setup Chrome driver
    setup_chrome_driver()
    
    # Test imports
    imports_ok = test_imports()
    
    # Create sample config
    create_sample_config()
    
    # Final status
    print("\n" + "="*60)
    print("🎉 SETUP COMPLETE!")
    print("="*60)
    
    if jupyter_ok and imports_ok:
        print("✅ Everything is ready to go!")
        print("\n🚀 Next steps:")
        print("1. Add your OpenAI API key to .env file")
        print("2. Run: jupyter notebook")
        print("3. Open seo_keyword_finder.ipynb")
        print("4. Start finding those low-competition keywords!")
    else:
        print("⚠️ Setup completed with some warnings")
        print("💡 Check the messages above and resolve any issues")
    
    print(f"\n📁 Project files:")
    print(f"   📓 seo_keyword_finder.ipynb - Main Notebook")
    print(f"   🔧 .env - Environment variables")
    print(f"   📋 requirements.txt - Dependencies")
    print(f"   📄 README.md - Documentation")
    
    print(f"\n🌟 Star the repo if this helps you!")
    print(f"🐛 Report issues on GitHub")
    print(f"💬 Contact: contact@usama.dev")

if __name__ == "__main__":
    main()
