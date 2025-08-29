import openai
import os
from typing import List, Dict, Any
import json
import re
from collections import Counter
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import warnings
warnings.filterwarnings('ignore')

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

class KeywordAnalyzer:
    def __init__(self, openai_api_key: str = None):
        """Initialize the keyword analyzer with OpenAI API key"""
        self.openai_api_key = openai_api_key or os.getenv('OPENAI_API_KEY')
        if self.openai_api_key:
            openai.api_key = self.openai_api_key
        
        self.stop_words = set(stopwords.words('english'))
        
        # Competition indicators (words that suggest high competition)
        self.high_competition_words = {
            'best', 'top', 'review', 'vs', 'comparison', 'buy', 'price', 
            'cheap', 'discount', 'sale', 'deal', 'affiliate', 'amazon',
            'product', 'brand', 'company', 'service', 'professional'
        }
        
        # Low competition indicators
        self.low_competition_words = {
            'how to', 'tutorial', 'guide', 'learn', 'beginner', 'start',
            'explain', 'understand', 'meaning', 'definition', 'what is',
            'why', 'when', 'where', 'example', 'sample', 'template'
        }
        
        # Intent classification patterns
        self.intent_patterns = {
            'informational': [
                r'\b(what|how|why|when|where|who)\b',
                r'\b(tutorial|guide|learn|explain|understand|meaning|definition)\b',
                r'\b(tips|advice|help|examples|samples)\b'
            ],
            'commercial': [
                r'\b(best|top|review|compare|vs|versus)\b',
                r'\b(buy|purchase|price|cost|cheap|discount|deal)\b',
                r'\b(product|service|tool|software|app)\b'
            ],
            'navigational': [
                r'\b(login|sign in|download|official|website)\b',
                r'\b(account|dashboard|portal|platform)\b'
            ],
            'transactional': [
                r'\b(buy|purchase|order|shop|store)\b',
                r'\b(price|cost|free|trial|subscription)\b',
                r'\b(discount|coupon|deal|sale|offer)\b'
            ]
        }
    
    def preprocess_keywords(self, keywords: List[str]) -> List[str]:
        """Clean and preprocess keywords"""
        processed = []
        for keyword in keywords:
            # Basic cleaning
            keyword = keyword.strip().lower()
            keyword = re.sub(r'[^\w\s]', '', keyword)  # Remove punctuation
            keyword = ' '.join(keyword.split())  # Normalize whitespace
            
            if len(keyword) > 2 and keyword not in processed:
                processed.append(keyword)
        
        return processed
    
    def analyze_competition_simple(self, keyword: str) -> Dict[str, Any]:
        """Simple rule-based competition analysis"""
        keyword_lower = keyword.lower()
        words = set(keyword_lower.split())
        
        # Calculate competition score
        high_comp_score = len(words.intersection(self.high_competition_words))
        low_comp_score = len(words.intersection(self.low_competition_words))
        
        # Word count factor (longer = usually less competitive)
        word_count = len(words)
        length_factor = min(word_count / 3, 2)  # Cap at 2
        
        # Final competition score (0-10, higher = more competitive)
        competition_score = max(0, min(10, 
            5 + (high_comp_score * 2) - (low_comp_score * 1.5) - length_factor
        ))
        
        # Competition level
        if competition_score <= 3:
            level = 'Low'
        elif competition_score <= 6:
            level = 'Medium'
        else:
            level = 'High'
        
        return {
            'competition_score': round(competition_score, 1),
            'competition_level': level,
            'word_count': word_count,
            'has_high_comp_words': high_comp_score > 0,
            'has_low_comp_words': low_comp_score > 0
        }
    
    def classify_intent(self, keyword: str) -> str:
        """Classify keyword intent using pattern matching"""
        keyword_lower = keyword.lower()
        
        intent_scores = {}
        for intent, patterns in self.intent_patterns.items():
            score = 0
            for pattern in patterns:
                matches = len(re.findall(pattern, keyword_lower))
                score += matches
            intent_scores[intent] = score
        
        # Return intent with highest score, default to informational
        if max(intent_scores.values()) == 0:
            return 'informational'
        
        return max(intent_scores, key=intent_scores.get)
    
    def cluster_keywords_simple(self, keywords: List[str], n_clusters: int = None) -> Dict[str, List[str]]:
        """Simple clustering based on common words"""
        if not keywords or len(keywords) < 2:
            return {'general': keywords}
        
        if n_clusters is None:
            n_clusters = min(max(2, len(keywords) // 5), 8)  # Dynamic cluster count
        
        try:
            # Use TF-IDF for clustering
            vectorizer = TfidfVectorizer(
                max_features=100,
                stop_words='english',
                ngram_range=(1, 2)
            )
            
            X = vectorizer.fit_transform(keywords)
            
            # Perform clustering
            kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
            cluster_labels = kmeans.fit_predict(X)
            
            # Group keywords by cluster
            clusters = {}
            for i, label in enumerate(cluster_labels):
                cluster_name = f'cluster_{label + 1}'
                if cluster_name not in clusters:
                    clusters[cluster_name] = []
                clusters[cluster_name].append(keywords[i])
            
            # Rename clusters based on most common words
            renamed_clusters = {}
            feature_names = vectorizer.get_feature_names_out()
            
            for i, (cluster_name, cluster_keywords) in enumerate(clusters.items()):
                # Get centroid for this cluster
                cluster_center = kmeans.cluster_centers_[i]
                
                # Find top features for this cluster
                top_indices = cluster_center.argsort()[-3:][::-1]
                top_features = [feature_names[idx] for idx in top_indices]
                
                # Create meaningful cluster name
                cluster_title = ' '.join(top_features[:2]).title()
                if not cluster_title or cluster_title in renamed_clusters:
                    cluster_title = f"Group {i + 1}"
                
                renamed_clusters[cluster_title] = cluster_keywords
            
            return renamed_clusters
            
        except Exception as e:
            print(f"Clustering failed: {e}, returning simple grouping")
            # Fallback: simple grouping by first word
            simple_clusters = {}
            for keyword in keywords:
                first_word = keyword.split()[0] if keyword.split() else 'general'
                if first_word not in simple_clusters:
                    simple_clusters[first_word] = []
                simple_clusters[first_word].append(keyword)
            
            return simple_clusters
    
    def analyze_with_ai(self, keywords: List[str], base_keyword: str) -> Dict[str, Any]:
        """Analyze keywords using OpenAI API"""
        if not self.openai_api_key:
            print("⚠️ No OpenAI API key provided, using simple analysis")
            return self.analyze_simple(keywords, base_keyword)
        
        try:
            # Prepare prompt
            keyword_list = '\n'.join(f"- {kw}" for kw in keywords[:50])  # Limit to avoid token limits
            
            prompt = f"""
Analyze these keywords related to '{base_keyword}' for SEO purposes:

{keyword_list}

Please provide analysis in JSON format with:
1. Group similar keywords into 3-6 clusters with descriptive names
2. For each keyword, estimate:
   - Competition level (Low/Medium/High)
   - Search intent (Informational/Commercial/Navigational/Transactional)
   - Estimated monthly searches (rough estimate)
3. Suggest 5-10 additional long-tail keywords

Format your response as valid JSON with this structure:
{{
    "clusters": {{
        "cluster_name": ["keyword1", "keyword2"]
    }},
    "keyword_analysis": {{
        "keyword": {{
            "competition": "Low/Medium/High",
            "intent": "intent_type",
            "estimated_searches": number
        }}
    }},
    "suggested_keywords": ["keyword1", "keyword2"],
    "insights": "Brief insights about the keyword landscape"
}}
"""

            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an SEO expert specializing in keyword research and analysis."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=2000,
                temperature=0.3
            )
            
            result = json.loads(response.choices[0].message.content)
            return result
            
        except Exception as e:
            print(f"AI analysis failed: {e}, falling back to simple analysis")
            return self.analyze_simple(keywords, base_keyword)
    
    def analyze_simple(self, keywords: List[str], base_keyword: str) -> Dict[str, Any]:
        """Simple rule-based analysis without AI"""
        processed_keywords = self.preprocess_keywords(keywords)
        
        # Analyze each keyword
        keyword_analysis = {}
        for keyword in processed_keywords:
            competition_data = self.analyze_competition_simple(keyword)
            intent = self.classify_intent(keyword)
            
            keyword_analysis[keyword] = {
                'competition': competition_data['competition_level'],
                'competition_score': competition_data['competition_score'],
                'intent': intent,
                'word_count': competition_data['word_count'],
                'estimated_searches': self._estimate_searches_simple(keyword)
            }
        
        # Cluster keywords
        clusters = self.cluster_keywords_simple(processed_keywords)
        
        # Generate additional keyword suggestions
        suggested_keywords = self._generate_suggestions_simple(base_keyword)
        
        return {
            'clusters': clusters,
            'keyword_analysis': keyword_analysis,
            'suggested_keywords': suggested_keywords,
            'insights': self._generate_insights_simple(keyword_analysis, clusters)
        }
    
    def _estimate_searches_simple(self, keyword: str) -> int:
        """Simple search volume estimation based on keyword characteristics"""
        word_count = len(keyword.split())
        
        # Base volume decreases with word count (long-tail = lower volume)
        base_volume = max(100, 5000 // (word_count ** 1.5))
        
        # Adjust based on competition indicators
        if any(word in keyword.lower() for word in self.high_competition_words):
            base_volume *= 2  # High competition usually means higher volume
        
        if any(phrase in keyword.lower() for phrase in ['how to', 'what is', 'tutorial']):
            base_volume *= 1.5  # Informational queries often have good volume
        
        # Add some randomness to make it more realistic
        import random
        variance = random.uniform(0.7, 1.3)
        
        return int(base_volume * variance)
    
    def _generate_suggestions_simple(self, base_keyword: str) -> List[str]:
        """Generate additional keyword suggestions"""
        suggestions = []
        
        # Common modifiers
        prefixes = ['best', 'top', 'free', 'how to', 'what is', 'learn']
        suffixes = ['tutorial', 'guide', 'tips', 'examples', 'tools', 'software', 'app', 'course']
        
        for prefix in prefixes[:3]:
            suggestions.append(f"{prefix} {base_keyword}")
        
        for suffix in suffixes[:4]:
            suggestions.append(f"{base_keyword} {suffix}")
        
        # Year-specific suggestions
        current_year = 2025
        suggestions.extend([
            f"{base_keyword} {current_year}",
            f"best {base_keyword} {current_year}",
            f"{base_keyword} trends {current_year}"
        ])
        
        return suggestions
    
    def _generate_insights_simple(self, keyword_analysis: Dict, clusters: Dict) -> str:
        """Generate insights about the keyword landscape"""
        total_keywords = len(keyword_analysis)
        low_comp_count = sum(1 for k in keyword_analysis.values() if k['competition'] == 'Low')
        medium_comp_count = sum(1 for k in keyword_analysis.values() if k['competition'] == 'Medium')
        high_comp_count = sum(1 for k in keyword_analysis.values() if k['competition'] == 'High')
        
        # Intent distribution
        intent_counts = Counter(k['intent'] for k in keyword_analysis.values())
        most_common_intent = intent_counts.most_common(1)[0][0] if intent_counts else 'informational'
        
        insights = f"""
Analyzed {total_keywords} keywords across {len(clusters)} clusters.
Competition Distribution: {low_comp_count} Low, {medium_comp_count} Medium, {high_comp_count} High.
Most common intent: {most_common_intent.title()}.
Recommendation: Focus on the {low_comp_count} low-competition keywords for quick wins.
"""
        
        return insights.strip()
    
    def create_dataframe(self, analysis_result: Dict) -> pd.DataFrame:
        """Convert analysis results to a pandas DataFrame"""
        rows = []
        
        keyword_analysis = analysis_result.get('keyword_analysis', {})
        clusters = analysis_result.get('clusters', {})
        
        # Create reverse mapping of keyword to cluster
        keyword_to_cluster = {}
        for cluster_name, keywords in clusters.items():
            for keyword in keywords:
                keyword_to_cluster[keyword] = cluster_name
        
        for keyword, data in keyword_analysis.items():
            row = {
                'keyword': keyword,
                'competition': data.get('competition', 'Unknown'),
                'competition_score': data.get('competition_score', 0),
                'intent': data.get('intent', 'informational'),
                'estimated_searches': data.get('estimated_searches', 0),
                'word_count': data.get('word_count', len(keyword.split())),
                'cluster': keyword_to_cluster.get(keyword, 'uncategorized')
            }
            rows.append(row)
        
        df = pd.DataFrame(rows)
        
        # Sort by competition score (ascending = easier first)
        if not df.empty:
            df = df.sort_values(['competition_score', 'estimated_searches'], 
                              ascending=[True, False])
        
        return df
    
    def export_results(self, analysis_result: Dict, filename: str = 'keyword_analysis.csv'):
        """Export results to CSV file"""
        df = self.create_dataframe(analysis_result)
        df.to_csv(filename, index=False)
        print(f"✅ Results exported to {filename}")
        return df

def analyze_keywords(keywords: List[str], base_keyword: str, 
                    use_ai: bool = True, openai_api_key: str = None) -> Dict[str, Any]:
    """Convenience function to analyze keywords"""
    analyzer = KeywordAnalyzer(openai_api_key)
    
    if use_ai and analyzer.openai_api_key:
        return analyzer.analyze_with_ai(keywords, base_keyword)
    else:
        return analyzer.analyze_simple(keywords, base_keyword)

if __name__ == "__main__":
    # Test the analyzer
    test_keywords = [
        "flutter ui design",
        "best flutter widgets",
        "flutter app development tutorial",
        "how to create flutter apps",
        "flutter vs react native",
        "flutter material design",
        "flutter custom widgets",
        "learn flutter programming"
    ]
    
    analyzer = KeywordAnalyzer()
    results = analyzer.analyze_simple(test_keywords, "flutter development")
    
    print("🎯 Analysis Results:")
    print(f"Found {len(results['clusters'])} clusters:")
    for cluster_name, keywords in results['clusters'].items():
        print(f"\n📁 {cluster_name}: {len(keywords)} keywords")
        for kw in keywords[:3]:
            analysis = results['keyword_analysis'][kw]
            print(f"  - {kw} ({analysis['competition']}, {analysis['intent']})")
    
    print(f"\n💡 Insights: {results['insights']}")
