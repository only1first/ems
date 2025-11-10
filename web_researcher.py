# web_researcher.py - Multi-engine web search with privacy focus
import requests
from bs4 import BeautifulSoup
import json
import re
import time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

try:
    from ddgs import DDGS
except ImportError:
    try:
        from duckduckgo_search import DDGS
    except ImportError:
        DDGS = None



class WebResearcher:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        
        
        # Search engines prioritized by privacy
        # If Brave API is available, use it first
        self.search_engines = []
        if self.brave_client:
            self.search_engines.append(('Brave Search API', self.search_brave_api))
        self.search_engines.extend([
            ('DuckDuckGo', self.search_duckduckgo),      # No tracking
            ('Brave Search Scrape', self.search_brave_scrape),  # Fallback scraping
            ('CoinDesk', self.scrape_crypto_news),        # Crypto fallback
        ])
        self.current_engine = 'Brave Search API' if self.brave_client else 'DuckDuckGo'
        
    def search_duckduckgo(self, query, max_results=5):
        """Search using DuckDuckGo (privacy-focused)"""
        if not DDGS:
            return []
            
        try:
            results = []
            # For news queries, use news search
            is_news = any(word in query.lower() for word in ['news', 'latest', 'today', 'recent', 'breaking', 'happened'])
            
            # Use DDGS with timeout and retries
            ddgs = DDGS(timeout=20)
            
            if is_news:
                search_results = list(ddgs.news(query, max_results=max_results))
            else:
                search_results = list(ddgs.text(query, max_results=max_results))
                
            for r in search_results:
                # Get snippet and clean it immediately
                raw_snippet = r.get('body', '') or r.get('excerpt', '') or r.get('description', '')
                
                # Basic cleaning at extraction time
                if raw_snippet:
                    # Fix word concatenation in the raw data
                    raw_snippet = re.sub(r'([a-z])([A-Z])', r'\1 \2', raw_snippet)
                
                results.append({
                    'title': r.get('title', ''),
                    'url': r.get('href', '') or r.get('url', ''),
                    'snippet': raw_snippet,
                    'date': r.get('date', ''),
                    'source': 'DuckDuckGo'
                })
            return results
        except Exception as e:
            error_msg = str(e).lower()
            if 'ratelimit' in error_msg or '202' in str(e):
                print(f"⚠️ Rate limited by DuckDuckGo, trying alternative method...")
                return self.scrape_crypto_news() if 'crypto' in query.lower() else []
            print(f"DuckDuckGo search error: {e}")
            return []
    
    def scrape_crypto_news(self):
        """Fallback: Scrape crypto news directly from CoinDesk"""
        try:
            print("📰 Fetching latest crypto news from CoinDesk...")
            url = "https://www.coindesk.com/"
            response = self.session.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            results = []
            # Find article headlines
            articles = soup.find_all(['article', 'div'], class_=lambda x: x and ('article' in str(x).lower() or 'story' in str(x).lower()), limit=5)
            
            for article in articles[:5]:
                title_elem = article.find(['h2', 'h3', 'h4', 'a'])
                if title_elem:
                    title = title_elem.get_text(strip=True)
                    link = title_elem.get('href', '') if title_elem.name == 'a' else ''
                    if link and not link.startswith('http'):
                        link = 'https://www.coindesk.com' + link
                    
                    snippet_elem = article.find('p')
                    snippet = snippet_elem.get_text(strip=True) if snippet_elem else title
                    
                    if title and len(title) > 10:
                        results.append({
                            'title': title,
                            'url': link or url,
                            'snippet': snippet,
                            'date': 'Today',
                            'source': 'CoinDesk'
                        })
            
            if results:
                print(f"✓ Found {len(results)} crypto news articles")
            return results
        except Exception as e:
            print(f"Failed to scrape crypto news: {e}")
            return []
    
    def search_brave_api(self, query, max_results=5):
        """Search using official Brave Search API (privacy-focused, most reliable)"""
        if not self.brave_client:
            return []
        
        try:
            print("🦁 Using Brave Search API (Official)...")
            
            # Determine search type
            is_news = any(word in query.lower() for word in ['news', 'latest', 'today', 'recent', 'breaking', 'happened'])
            
            # Perform search
            if is_news:
                search_results = self.brave_client.search(q=query, count=max_results, search_lang='en', freshness='pd')
            else:
                search_results = self.brave_client.search(q=query, count=max_results, search_lang='en')
            
            results = []
            
            # Parse web results
            if hasattr(search_results, 'web') and search_results.web:
                for result in search_results.web.results[:max_results]:
                    results.append({
                        'title': result.title,
                        'url': result.url,
                        'snippet': result.description or '',
                        'date': getattr(result, 'age', ''),
                        'source': 'Brave Search API'
                    })
            
            # If news search, also check news results
            if is_news and hasattr(search_results, 'news') and search_results.news:
                for result in search_results.news.results[:max_results]:
                    results.append({
                        'title': result.title,
                        'url': result.url,
                        'snippet': result.description or '',
                        'date': getattr(result, 'age', ''),
                        'source': 'Brave Search API (News)'
                    })
            
            if results:
                print(f"✓ Found {len(results)} results from Brave Search API")
            return results
            
        except Exception as e:
            print(f"⚠️ Brave Search API error: {e}")
            return []
    
    def search_brave_scrape(self, query, max_results=5):
        """Search using Brave Search web scraping (fallback method)"""
        try:
            print("🦁 Trying Brave Search (Scraping)...")
            # Brave search via web scraping (fallback when API is not available)
            search_url = f"https://search.brave.com/search?q={requests.utils.quote(query)}"
            response = self.session.get(search_url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            results = []
            # Find search results (simplified scraping)
            for item in soup.find_all('div', class_=lambda x: x and 'snippet' in str(x).lower(), limit=max_results):
                title_elem = item.find(['h2', 'h3', 'a'])
                if title_elem:
                    title = title_elem.get_text(strip=True)
                    url = title_elem.get('href', '')
                    snippet = item.get_text(strip=True)[:200]
                    
                    if title and url:
                        results.append({
                            'title': title,
                            'url': url,
                            'snippet': snippet,
                            'date': '',
                            'source': 'Brave Search (Scrape)'
                        })
            return results
        except Exception as e:
            print(f"Brave Search scraping error: {e}")
            return []
    
    def search_web(self, query, max_results=5):
        """Search the web using multiple privacy-focused engines with fallback"""
        print(f"🔍 Searching with privacy-focused engines...")
        
        # Try engines in order of priority
        for engine_name, engine_func in self.search_engines:
            # Skip crypto-specific engine for non-crypto queries
            if engine_name == 'CoinDesk' and not any(word in query.lower() for word in ['crypto', 'bitcoin', 'ethereum', 'blockchain']):
                continue
                
            try:
                print(f"🔒 Using {engine_name}...")
                results = engine_func(query, max_results) if engine_name != 'CoinDesk' else engine_func()
                
                if results:
                    self.current_engine = engine_name
                    print(f"✓ Found {len(results)} results from {engine_name}")
                    return results
            except Exception as e:
                print(f"⚠️ {engine_name} failed, trying next engine...")
                continue
        
        print("⚠️ All search engines failed. Try again in a moment.")
        return []
    
    def _filter_relevant_results(self, results, question):
        """Filter out completely irrelevant search results"""
        q_lower = question.lower()
        
        # Extract key topics from question
        key_terms = []
        if 'daisy' in q_lower or 'daisies' in q_lower:
            key_terms.extend(['daisy', 'daisies', 'flower', 'petal', 'garden', 'plant'])
        if 'color' in q_lower or 'colour' in q_lower:
            key_terms.extend(['color', 'colour', 'white', 'yellow', 'pink'])
        if 'crypto' in q_lower or 'bitcoin' in q_lower:
            key_terms.extend(['crypto', 'bitcoin', 'blockchain', 'cryptocurrency'])
        
        if not key_terms:
            return results  # No filtering if we can't identify topic
        
        filtered = []
        for result in results:
            title_lower = result['title'].lower()
            snippet_lower = result['snippet'].lower() if result['snippet'] else ''
            
            # Check if result contains any key terms
            relevant = any(term in title_lower or term in snippet_lower for term in key_terms)
            
            # Filter out obviously wrong results
            wrong_terms = ['peter scully', 'criminal', 'great gatsby', 'eye color', 'wavelength physics']
            is_wrong = any(term in title_lower or term in snippet_lower for term in wrong_terms)
            
            if relevant and not is_wrong:
                filtered.append(result)
                print(f"✓ Kept: {result['title'][:60]}...")
            else:
                print(f"✗ Filtered: {result['title'][:60]}... (not relevant)")
        
        return filtered
    
    def _improve_query(self, query):
        """Improve query formulation for better search results"""
        q_lower = query.lower()
        original_query = query
        
        # Fix common problematic terms
        replacements = {
            'frequency': 'most common',
            'networh': 'network',
            'google networh': 'Google Cloud Network',
            'google network': 'Google Cloud Network',
        }
        
        for old, new in replacements.items():
            if old in q_lower:
                query = query.replace(old, new)
                print(f"🔧 Fixed '{old}' → '{new}'")
        
        # Add context for specific domains - NBA queries
        if 'nba' in q_lower:
            if 'star' in q_lower or 'player' in q_lower:
                # Check if asking about current vs all-time
                if any(word in q_lower for word in ['now', 'today', 'current', 'currently', '2025', '2024', 'this year', 'right now']):
                    # Current player query
                    query = "best NBA players right now 2025 season"
                    print(f"🔧 Current NBA query: '{query}'")
                elif any(word in q_lower for word in ['all time', 'ever', 'history', 'greatest']):
                    # All-time query
                    query = "greatest NBA players of all time GOAT"
                    print(f"🔧 All-time NBA query: '{query}'")
                else:
                    # Default to current
                    query = "best NBA players 2025 season rankings"
                    print(f"🔧 NBA query (defaulting to current): '{query}'")
        
        # Add context for color queries
        if 'color' in q_lower or 'colour' in q_lower:
            if any(word in q_lower for word in ['daisy', 'flower', 'plant']):
                # Make it clear we're asking about flowers
                if 'daisy' in q_lower and 'color' in q_lower:
                    query = "daisy flower colors most common varieties"
                    print(f"🔧 Flower color query: '{query}'")
        
        if query != original_query:
            print(f"🔧 Improved: '{original_query}' → '{query}'")
        
        return query
    
    def extract_text_from_url(self, url, max_chars=2000):
        """Extract main text content from a webpage"""
        try:
            response = self.session.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(["script", "style", "nav", "footer", "header"]):
                script.decompose()
            
            # Get text
            text = soup.get_text()
            lines = (line.strip() for line in text.splitlines())
            chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
            text = ' '.join(chunk for chunk in chunks if chunk)
            
            return text[:max_chars]
        except Exception as e:
            print(f"Error extracting from {url}: {e}")
            return ""
    
    def research_question(self, question):
        """Research a question and compile answer with sources"""
        # Clean the query
        clean_query = question.strip()
        
        print(f"🔍 RESEARCH CALLED WITH: '{clean_query}'")
        
        # Remove greeting words if present
        greeting_words = ['hey', 'hi', 'hello', 'yo', 'sup', 'howdy']
        words = clean_query.split()
        clean_words = [w for w in words if w.lower() not in greeting_words]
        if clean_words and len(clean_words) < len(words):
            clean_query = ' '.join(clean_words)
            print(f"🔍 Cleaned query: '{clean_query}'")
        
        # Improve query formulation for better results
        clean_query = self._improve_query(clean_query)
        
        print(f"🔍 Searching DuckDuckGo for: '{clean_query}'")
        
        # Search the web (always fresh search, no caching)
        results = self.search_web(clean_query, max_results=5)
        
        if not results:
            return {
                'answer': 'Could not find information online. Please check your internet connection.',
                'sources': []
            }
        
        # Filter out completely irrelevant results
        filtered_results = self._filter_relevant_results(results, question)
        
        if not filtered_results:
            print("⚠️ All results filtered as irrelevant, using original results")
            filtered_results = results[:3]  # Use top 3 if filtering was too aggressive
        
        # Compile information and sources
        sources = []
        detailed_items = []
        
        for i, result in enumerate(filtered_results, 1):
            snippet = result['snippet']
            url = result['url']
            title = result['title']
            date = result.get('date', '')
            
            # Clean up snippet: fix formatting issues
            if snippet:
                # Remove URLs from snippet
                snippet = re.sub(r'http[s]?://\S+', '', snippet)
                snippet = re.sub(r'www\.\S+', '', snippet)
                # Remove domain breadcrumbs
                snippet = re.sub(r'[a-z]+\.[a-z]+\.[a-z]+', '', snippet, flags=re.IGNORECASE)
                snippet = re.sub(r'[a-z]+\.com', '', snippet, flags=re.IGNORECASE)
                # Fix common text concatenation issues
                snippet = re.sub(r'([a-z])([A-Z])', r'\1 \2', snippet)  # Add space between camelCase
                snippet = re.sub(r'([a-z])(news|News)', r'\1 \2', snippet)  # Fix 'onlinenews'
                snippet = re.sub(r'(breaking|Breaking)([A-Za-z])', r'\1 \2', snippet)  # Fix 'breakingnews'
                # Remove special characters and normalize spaces
                snippet = re.sub(r'[›»|]', ' ', snippet)
                snippet = re.sub(r'\s+', ' ', snippet)
                # Clean up title duplicates
                snippet = snippet.replace(title, '').strip()
                # Limit length and ensure complete sentences
                if len(snippet) > 400:
                    snippet = snippet[:400]
                    # Try to end at a sentence
                    last_period = snippet.rfind('.')
                    if last_period > 200:
                        snippet = snippet[:last_period + 1]
                snippet = snippet.strip()
            
            # Store source metadata separately
            sources.append({
                'title': title,
                'url': url,
                'date': date,
                'snippet': snippet,
                'reference': f"[{i}]"
            })
            
            # Create clean, readable list item
            if snippet and len(snippet) > 20:
                date_str = f"\n   📅 {date}" if date else ""
                detailed_items.append(
                    f"{i}. {title}{date_str}\n   {snippet}"
                )
        
        # Create natural summary answer
        if detailed_items:
            # Create a brief intro based on the query
            if 'news' in question.lower() or 'latest' in question.lower():
                intro = "Here are the latest updates I found:"
            else:
                intro = "Based on my research:"
            
            # Format: Intro + empty line + numbered list with spacing
            answer = f"{intro}\n\n" + "\n\n".join(detailed_items[:5])
        else:
            answer = "Found results but could not extract details."
        
        # Return formatted answer
        return {
            'answer': answer,
            'sources': sources,
            'raw_answer': answer
        }
    
    def auto_learn_from_web(self, topic, num_facts=5):
        """Automatically learn facts about a topic from the web"""
        print(f"📚 Auto-learning about: {topic}")
        
        results = self.search_web(f"facts about {topic}", max_results=num_facts)
        learned = []
        
        for result in results:
            question = f"What is {topic}?"
            answer = result['snippet']
            source = result['url']
            
            learned.append({
                'q': question,
                'a': f"{answer}\nSource: {source}"
            })
        
        return learned
