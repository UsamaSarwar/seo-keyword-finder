#!/usr/bin/env python3
"""
Command Line Interface for SEO Keyword Finder
"""

import argparse
import sys
import os
from typing import Optional

def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="SEO Keyword Finder - AI-Powered Low Competition Keyword Research Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  seo-keyword-finder --keyword "python tutorial" --output results.csv
  seo-keyword-finder --notebook  # Launch Jupyter notebook
  seo-keyword-finder --setup     # Run setup wizard
        """
    )
    
    parser.add_argument(
        "--keyword", "-k",
        type=str,
        help="Target keyword to research"
    )
    
    parser.add_argument(
        "--output", "-o", 
        type=str,
        default="keyword_results.csv",
        help="Output file path (default: keyword_results.csv)"
    )
    
    parser.add_argument(
        "--notebook", "-n",
        action="store_true",
        help="Launch Jupyter notebook interface"
    )
    
    parser.add_argument(
        "--setup", "-s",
        action="store_true", 
        help="Run setup wizard"
    )
    
    parser.add_argument(
        "--test", "-t",
        action="store_true",
        help="Run system tests"
    )
    
    parser.add_argument(
        "--version", "-v",
        action="version",
        version="SEO Keyword Finder 1.0.0"
    )
    
    args = parser.parse_args()
    
    # Handle different commands
    if args.notebook:
        launch_notebook()
    elif args.setup:
        run_setup()
    elif args.test:
        run_tests()
    elif args.keyword:
        analyze_keyword(args.keyword, args.output)
    else:
        parser.print_help()

def launch_notebook():
    """Launch Jupyter notebook"""
    try:
        import subprocess
        import os
        
        # Find the notebook file
        notebook_path = find_notebook_path()
        if notebook_path:
            print(f"🚀 Launching Jupyter notebook: {notebook_path}")
            subprocess.run(["jupyter", "notebook", notebook_path])
        else:
            print("❌ Notebook file not found. Run from the project directory.")
            sys.exit(1)
            
    except FileNotFoundError:
        print("❌ Jupyter not found. Install with: pip install jupyter")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Failed to launch notebook: {e}")
        sys.exit(1)

def run_setup():
    """Run setup wizard"""
    try:
        # Add project root to sys.path to find tests module
        import sys
        from pathlib import Path
        
        # Find project root (directory containing src/)
        current_path = Path(__file__).resolve()
        project_root = None
        
        for parent in current_path.parents:
            if (parent / 'src').exists() and (parent / 'tests').exists():
                project_root = parent
                break
        
        if project_root and str(project_root) not in sys.path:
            sys.path.insert(0, str(project_root))
        
        from tests.setup import main as setup_main
        setup_main()
    except ImportError:
        print("❌ Setup module not found. Make sure you're in the project directory.")
        sys.exit(1)

def run_tests():
    """Run system tests"""
    try:
        # Add project root to sys.path to find tests module
        import sys
        from pathlib import Path
        
        # Find project root (directory containing src/)
        current_path = Path(__file__).resolve()
        project_root = None
        
        for parent in current_path.parents:
            if (parent / 'src').exists() and (parent / 'tests').exists():
                project_root = parent
                break
        
        if project_root and str(project_root) not in sys.path:
            sys.path.insert(0, str(project_root))
        
        from tests.test_setup import main as test_main
        test_main()
    except ImportError:
        print("❌ Test module not found. Make sure you're in the project directory.")
        sys.exit(1)

def analyze_keyword(keyword: str, output_file: str):
    """Analyze a keyword using the CLI"""
    try:
        from seo_keyword_finder import quick_analysis, export_to_csv
        
        print(f"🔍 Analyzing keyword: '{keyword}'")
        
        # Run quick analysis
        df = quick_analysis([keyword], keyword)
        
        if not df.empty:
            # Export results
            export_to_csv(df, output_file)
            print(f"✅ Results saved to: {output_file}")
        else:
            print("❌ No results found")
            sys.exit(1)
            
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Try running: pip install -e .")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        sys.exit(1)

def find_notebook_path() -> Optional[str]:
    """Find the main notebook file"""
    possible_paths = [
        "notebooks/seo_keyword_finder.ipynb",
        "seo_keyword_finder.ipynb",
        "../notebooks/seo_keyword_finder.ipynb"
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            return path
    return None

if __name__ == "__main__":
    main()
