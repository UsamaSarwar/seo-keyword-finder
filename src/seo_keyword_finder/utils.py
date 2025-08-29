import os
import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

def setup_plotting_style():
    """Set up consistent plotting style"""
    plt.style.use('default')
    sns.set_palette("husl")
    
    # Set default figure size
    plt.rcParams['figure.figsize'] = (12, 8)
    plt.rcParams['font.size'] = 10

def clean_keywords(keywords: List[str]) -> List[str]:
    """Clean and filter keywords"""
    cleaned = []
    for keyword in keywords:
        if isinstance(keyword, str):
            keyword = keyword.strip().lower()
            if len(keyword) > 2 and keyword not in cleaned:
                cleaned.append(keyword)
    return cleaned

def flatten_keyword_dict(keyword_dict: Dict[str, List[str]]) -> List[str]:
    """Flatten dictionary of keyword lists into single list"""
    all_keywords = []
    for category, keywords in keyword_dict.items():
        if isinstance(keywords, list):
            all_keywords.extend(keywords)
        elif isinstance(keywords, str):
            all_keywords.append(keywords)
    return clean_keywords(all_keywords)

def estimate_difficulty(keyword: str) -> str:
    """Simple keyword difficulty estimation"""
    words = keyword.lower().split()
    word_count = len(words)
    
    # High competition indicators
    high_comp_words = {'best', 'top', 'review', 'vs', 'buy', 'price', 'cheap'}
    # Low competition indicators  
    low_comp_words = {'how', 'what', 'why', 'tutorial', 'guide', 'learn', 'beginner'}
    
    high_score = sum(1 for word in words if word in high_comp_words)
    low_score = sum(1 for word in words if word in low_comp_words)
    
    # Calculate difficulty
    if word_count >= 4 and low_score > 0:
        return 'Low'
    elif high_score > 0 or word_count <= 2:
        return 'High'
    else:
        return 'Medium'

def classify_intent(keyword: str) -> str:
    """Classify search intent"""
    keyword_lower = keyword.lower()
    
    # Intent patterns
    if any(word in keyword_lower for word in ['how', 'what', 'why', 'when', 'where', 'tutorial', 'guide', 'learn']):
        return 'Informational'
    elif any(word in keyword_lower for word in ['best', 'top', 'review', 'compare', 'vs']):
        return 'Commercial'
    elif any(word in keyword_lower for word in ['buy', 'price', 'purchase', 'order', 'discount']):
        return 'Transactional'
    else:
        return 'Navigational'

def estimate_search_volume(keyword: str) -> int:
    """Estimate monthly search volume"""
    word_count = len(keyword.split())
    base_volume = max(50, 2000 // (word_count ** 1.2))
    
    # Adjust based on keyword characteristics
    if 'how' in keyword.lower() or 'what' in keyword.lower():
        base_volume *= 1.5
    if 'best' in keyword.lower() or 'top' in keyword.lower():
        base_volume *= 2
    
    return int(base_volume)

def create_sample_output():
    """Create sample output data for demonstration"""
    sample_keywords = [
        "flutter ui design",
        "best flutter widgets",
        "flutter tutorial for beginners",
        "how to create flutter apps",
        "flutter vs react native",
        "flutter material design components",
        "flutter custom widget tutorial",
        "learn flutter development",
        "flutter app development guide",
        "flutter state management"
    ]
    
    data = []
    for keyword in sample_keywords:
        data.append({
            'keyword': keyword,
            'difficulty': estimate_difficulty(keyword),
            'intent': classify_intent(keyword),
            'estimated_volume': estimate_search_volume(keyword),
            'word_count': len(keyword.split())
        })
    
    return pd.DataFrame(data)

def display_results_table(df: pd.DataFrame, max_rows: int = 20) -> None:
    """Display results in a formatted table"""
    if df.empty:
        print("❌ No keywords to display")
        return
    
    print(f"\n🎯 Top {min(len(df), max_rows)} Keywords Analysis:")
    print("=" * 80)
    
    # Format the display
    display_df = df.head(max_rows).copy()
    
    # Add emoji indicators for difficulty/competition
    difficulty_emoji = {'Low': '🟢', 'Medium': '🟡', 'High': '🔴'}
    
    # Check which column exists for competition/difficulty
    if 'difficulty' in display_df.columns:
        display_df['Competition'] = display_df['difficulty'].map(lambda x: f"{difficulty_emoji.get(x, '⚪')} {x}")
    elif 'competition' in display_df.columns:
        display_df['Competition'] = display_df['competition'].map(lambda x: f"{difficulty_emoji.get(x, '⚪')} {x}")
    
    # Intent emoji
    intent_emoji = {
        'Informational': '📚',
        'Commercial': '🛒', 
        'Transactional': '💳',
        'Navigational': '🧭'
    }
    if 'intent' in display_df.columns:
        display_df['Intent'] = display_df['intent'].map(lambda x: f"{intent_emoji.get(x, '❓')} {x}")
    
    # Select columns to display - check what's available
    preferred_columns = ['keyword', 'Competition', 'Intent', 'estimated_searches', 'estimated_volume', 'word_count', 'competition_score']
    available_columns = [col for col in preferred_columns if col in display_df.columns]
    
    print(display_df[available_columns].to_string(index=False, max_colwidth=40))
    print("=" * 80)

def create_competition_chart(df: pd.DataFrame, save_path: str = None) -> None:
    """Create competition distribution chart"""
    if df.empty or 'difficulty' not in df.columns:
        return
    
    setup_plotting_style()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Pie chart of competition levels
    competition_counts = df['difficulty'].value_counts()
    colors = ['#2ecc71', '#f39c12', '#e74c3c']  # Green, Orange, Red
    
    ax1.pie(competition_counts.values, labels=competition_counts.index, autopct='%1.1f%%', 
            colors=colors, startangle=90)
    ax1.set_title('Competition Level Distribution', fontsize=14, fontweight='bold')
    
    # Bar chart of intent distribution
    if 'intent' in df.columns:
        intent_counts = df['intent'].value_counts()
        bars = ax2.bar(intent_counts.index, intent_counts.values, 
                      color=['#3498db', '#9b59b6', '#e67e22', '#1abc9c'])
        ax2.set_title('Search Intent Distribution', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Intent Type')
        ax2.set_ylabel('Number of Keywords')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}', ha='center', va='bottom')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"📊 Chart saved to {save_path}")
    
    plt.show()

def create_interactive_dashboard(df: pd.DataFrame, save_path: str = None) -> None:
    """Create interactive dashboard with plotly"""
    if df.empty:
        return
    
    # Create subplots
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Competition vs Volume', 'Intent Distribution', 
                       'Word Count Distribution', 'Top Keywords by Volume'),
        specs=[[{"secondary_y": False}, {"type": "pie"}],
               [{"type": "histogram"}, {"type": "bar"}]]
    )
    
    # Scatter plot: Competition vs Volume
    if all(col in df.columns for col in ['difficulty', 'estimated_volume', 'keyword']):
        fig.add_trace(
            go.Scatter(x=df['estimated_volume'], y=df['difficulty'],
                      mode='markers', text=df['keyword'],
                      hovertemplate='<b>%{text}</b><br>Volume: %{x}<br>Difficulty: %{y}<extra></extra>',
                      name='Keywords'),
            row=1, col=1
        )
    
    # Intent pie chart
    if 'intent' in df.columns:
        intent_counts = df['intent'].value_counts()
        fig.add_trace(
            go.Pie(labels=intent_counts.index, values=intent_counts.values, name="Intent"),
            row=1, col=2
        )
    
    # Word count histogram
    if 'word_count' in df.columns:
        fig.add_trace(
            go.Histogram(x=df['word_count'], name="Word Count", nbinsx=10),
            row=2, col=1
        )
    
    # Top keywords by volume
    if 'estimated_volume' in df.columns and 'keyword' in df.columns:
        top_keywords = df.nlargest(10, 'estimated_volume')
        fig.add_trace(
            go.Bar(x=top_keywords['estimated_volume'], y=top_keywords['keyword'],
                  orientation='h', name="Volume"),
            row=2, col=2
        )
    
    # Update layout
    fig.update_layout(
        title_text="📊 SEO Keywords Analysis Dashboard",
        title_x=0.5,
        showlegend=False,
        height=800,
        font=dict(size=12)
    )
    
    # Update axes labels
    fig.update_xaxes(title_text="Estimated Volume", row=1, col=1)
    fig.update_yaxes(title_text="Competition Level", row=1, col=1)
    fig.update_xaxes(title_text="Word Count", row=2, col=1)
    fig.update_yaxes(title_text="Frequency", row=2, col=1)
    fig.update_xaxes(title_text="Volume", row=2, col=2)
    fig.update_yaxes(title_text="Keyword", row=2, col=2)
    
    if save_path:
        fig.write_html(save_path)
        print(f"📊 Interactive dashboard saved to {save_path}")
    
    return fig

def export_to_csv(df: pd.DataFrame, filename: str = 'keywords_export.csv'):
    """Export DataFrame to CSV"""
    if df.empty:
        print("❌ No data to export")
        return
    
    try:
        df.to_csv(filename, index=False)
        print(f"✅ Data exported to {filename}")
        print(f"📁 Exported {len(df)} keywords")
    except Exception as e:
        print(f"❌ Export failed: {e}")

def export_to_excel(df: pd.DataFrame, filename: str = 'keywords_export.xlsx'):
    """Export DataFrame to Excel with formatting"""
    if df.empty:
        print("❌ No data to export")
        return
    
    try:
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Keywords', index=False)
            
            # Get the workbook and worksheet
            workbook = writer.book
            worksheet = writer.sheets['Keywords']
            
            # Auto-adjust column widths
            for column in worksheet.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[column_letter].width = adjusted_width
        
        print(f"✅ Data exported to {filename}")
        print(f"📁 Exported {len(df)} keywords")
    except Exception as e:
        print(f"❌ Excel export failed: {e}")

def generate_content_ideas(df: pd.DataFrame, base_keyword: str, n_ideas: int = 10) -> List[str]:
    """Generate content ideas based on keywords"""
    if df.empty or 'keyword' not in df.columns:
        return []
    
    content_ideas = []
    
    # Focus on informational keywords for content ideas
    informational_keywords = df[df.get('intent', '') == 'Informational']['keyword'].tolist()
    
    templates = [
        "The Ultimate Guide to {keyword}",
        "How to Master {keyword}: A Step-by-Step Tutorial", 
        "{keyword}: Everything You Need to Know",
        "Top 10 Tips for {keyword}",
        "{keyword} for Beginners: A Complete Guide",
        "Advanced {keyword} Techniques and Best Practices",
        "{keyword} vs Alternatives: Which is Better?",
        "Common {keyword} Mistakes and How to Avoid Them",
        "{keyword} Examples and Case Studies",
        "The Future of {keyword}: Trends and Predictions"
    ]
    
    # Generate ideas from informational keywords
    for keyword in informational_keywords[:n_ideas//2]:
        template = templates[len(content_ideas) % len(templates)]
        idea = template.format(keyword=keyword.title())
        content_ideas.append(idea)
    
    # Generate ideas from base keyword variations
    base_variations = [
        f"Complete {base_keyword} Tutorial",
        f"Best {base_keyword} Tools and Resources",
        f"{base_keyword} Trends in 2025",
        f"Free {base_keyword} Course for Beginners",
        f"{base_keyword} Checklist and Templates"
    ]
    
    content_ideas.extend(base_variations[:n_ideas - len(content_ideas)])
    
    return content_ideas[:n_ideas]

def print_summary_stats(df: pd.DataFrame):
    """Print summary statistics"""
    if df.empty:
        print("❌ No data to summarize")
        return
    
    print(f"\n📈 Summary Statistics:")
    print(f"📊 Total Keywords: {len(df)}")
    
    if 'difficulty' in df.columns:
        difficulty_counts = df['difficulty'].value_counts()
        print(f"🟢 Low Competition: {difficulty_counts.get('Low', 0)}")
        print(f"🟡 Medium Competition: {difficulty_counts.get('Medium', 0)}")
        print(f"🔴 High Competition: {difficulty_counts.get('High', 0)}")
    
    if 'intent' in df.columns:
        intent_counts = df['intent'].value_counts()
        print(f"\n🎯 Intent Distribution:")
        for intent, count in intent_counts.items():
            print(f"   {intent}: {count}")
    
    if 'estimated_volume' in df.columns:
        avg_volume = df['estimated_volume'].mean()
        max_volume = df['estimated_volume'].max()
        print(f"\n📊 Volume Stats:")
        print(f"   Average: {avg_volume:.0f}")
        print(f"   Maximum: {max_volume:.0f}")
    
    if 'word_count' in df.columns:
        avg_words = df['word_count'].mean()
        print(f"\n📝 Average Words per Keyword: {avg_words:.1f}")

# Utility function for quick analysis
def quick_analysis(keywords: List[str], base_keyword: str = "keywords") -> pd.DataFrame:
    """Quick keyword analysis and display"""
    if not keywords:
        print("❌ No keywords provided")
        return pd.DataFrame()
    
    # Clean keywords
    cleaned_keywords = clean_keywords(keywords)
    
    # Create analysis DataFrame
    data = []
    for keyword in cleaned_keywords:
        data.append({
            'keyword': keyword,
            'difficulty': estimate_difficulty(keyword),
            'intent': classify_intent(keyword),
            'estimated_volume': estimate_search_volume(keyword),
            'word_count': len(keyword.split())
        })
    
    df = pd.DataFrame(data)
    
    # Sort by difficulty (Low first) then by volume (High first)
    difficulty_order = {'Low': 1, 'Medium': 2, 'High': 3}
    df['difficulty_rank'] = df['difficulty'].map(difficulty_order)
    df = df.sort_values(['difficulty_rank', 'estimated_volume'], ascending=[True, False])
    df = df.drop('difficulty_rank', axis=1)
    
    # Display results
    print_summary_stats(df)
    display_results_table(df)
    
    # Generate content ideas
    content_ideas = generate_content_ideas(df, base_keyword)
    if content_ideas:
        print(f"\n💡 Content Ideas based on '{base_keyword}':")
        for i, idea in enumerate(content_ideas, 1):
            print(f"   {i}. {idea}")
    
    return df

if __name__ == "__main__":
    # Test with sample data
    sample_df = create_sample_output()
    print("🧪 Testing utils with sample data:")
    print_summary_stats(sample_df)
    display_results_table(sample_df)
    
    # Test quick analysis
    test_keywords = [
        "flutter tutorial",
        "best flutter widgets", 
        "how to learn flutter",
        "flutter vs react native",
        "flutter app development"
    ]
    
    print("\n" + "="*50)
    print("🚀 Quick Analysis Test:")
    result_df = quick_analysis(test_keywords, "flutter development")
