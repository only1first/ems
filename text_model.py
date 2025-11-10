# text_model.py - Advanced learning AI with semantic understanding
import torch
import torch.nn as nn
import json
import re
import os
from collections import Counter
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class AdvancedTextAI:
    def __init__(self, enable_web_search=True):
        self.knowledge_base = []
        self.vectorizer = TfidfVectorizer(max_features=500, ngram_range=(1, 3))
        self.question_vectors = None
        self.trained = False
        self.enable_web_search = enable_web_search
        self.web_researcher = None
        
        if enable_web_search:
            try:
                from web_researcher import WebResearcher
                self.web_researcher = WebResearcher()
            except ImportError:
                print("Web search not available. Install: pip install requests beautifulsoup4 duckduckgo-search")
                self.enable_web_search = False
        
        self.load_knowledge()
        
    def load_knowledge(self):
        kb_file = os.path.join(os.path.dirname(__file__), 'knowledge_base.json')
        if os.path.exists(kb_file):
            with open(kb_file, 'r', encoding='utf-8') as f:
                self.knowledge_base = json.load(f)
                if self.knowledge_base:
                    self.train_on_knowledge()
        else:
            self.initialize_default_knowledge()
            
    def initialize_default_knowledge(self):
        self.knowledge_base = [
            {"q": "What is artificial intelligence?", "a": "AI is the simulation of human intelligence by machines, including learning, reasoning, and self-correction."},
            {"q": "How does machine learning work?", "a": "Machine learning uses algorithms to analyze data, learn patterns, and make decisions with minimal human intervention."},
            {"q": "What is deep learning?", "a": "Deep learning is a subset of ML using neural networks with multiple layers to analyze data hierarchically."},
            {"q": "What is computer vision?", "a": "Computer vision enables machines to interpret and understand visual information from images and videos."},
            {"q": "How do neural networks learn?", "a": "Neural networks learn by adjusting weights through backpropagation based on errors in predictions."},
            {"q": "What is natural language processing?", "a": "NLP enables computers to understand, interpret, and generate human language."},
            {"q": "What is supervised learning?", "a": "Supervised learning trains models on labeled data where correct answers are known."},
            {"q": "What is unsupervised learning?", "a": "Unsupervised learning finds patterns in data without labeled outputs."},
            {"q": "What is reinforcement learning?", "a": "Reinforcement learning trains agents through rewards and penalties in an environment."},
            {"q": "How does image generation work?", "a": "Image generation uses neural networks like GANs or diffusion models to create new images from patterns learned in training data."}
        ]
        self.save_knowledge()
        self.train_on_knowledge()
        
    def train_on_knowledge(self):
        if len(self.knowledge_base) == 0:
            return
        questions = [item['q'] for item in self.knowledge_base]
        self.question_vectors = self.vectorizer.fit_transform(questions)
        self.trained = True
        
    def add_knowledge(self, question, answer):
        self.knowledge_base.append({"q": question, "a": answer})
        self.save_knowledge()
        self.train_on_knowledge()
        
    def save_knowledge(self):
        kb_file = os.path.join(os.path.dirname(__file__), 'knowledge_base.json')
        with open(kb_file, 'w', encoding='utf-8') as f:
            json.dump(self.knowledge_base, f, indent=2, ensure_ascii=False)
            
    def respond(self, question, use_web=True):
        """Simple response without sources (backward compatible)"""
        result = self.respond_with_sources(question, use_web)
        if isinstance(result, dict):
            return result['answer']
        return result
    
    def respond_with_sources(self, question, use_web=True):
        """Respond with answer and sources"""
        q_lower = question.lower().strip()
        
        print(f"DEBUG: Processing question: '{question}'")
        print(f"DEBUG: use_web={use_web}")
        
        # For time-sensitive or statistical queries, always search fresh
        is_time_sensitive = any(word in q_lower for word in [
            'news', 'latest', 'today', 'recent', 'current', 'breaking', 'happened', 'now', 'right now', 'currently',
            'percentage', 'statistics', 'data', 'how many', 'which countries', 'nations',
            'show', 'compare', 'top', 'most', 'least', 'biggest', 'frequency', 'what', 'who is', 'this year', '2025', '2024'
        ])
        
        print(f"DEBUG: is_time_sensitive={is_time_sensitive}")
        
        if is_time_sensitive and use_web and self.web_researcher:
            print("🔄 Fetching fresh results...")
            return self._search_and_learn_with_sources(question)
        
        # For other queries, check knowledge base first
        if not self.trained or len(self.knowledge_base) == 0:
            # If no knowledge, try web search directly
            if use_web and self.web_researcher:
                return self._search_and_learn_with_sources(question)
            return "I haven't learned enough yet. Please teach me by adding knowledge!"
        
        # Exact match first
        for item in self.knowledge_base:
            if item['q'].lower() == q_lower:
                return item['a']
        
        # Semantic similarity search
        q_vector = self.vectorizer.transform([question])
        similarities = cosine_similarity(q_vector, self.question_vectors)[0]
        best_idx = np.argmax(similarities)
        best_score = similarities[best_idx]
        
        print(f"DEBUG: Best match score: {best_score:.3f} for '{self.knowledge_base[best_idx]['q'][:60]}...'")
        
        # Increased threshold to avoid bad matches
        if best_score > 0.5:
            answer = self.knowledge_base[best_idx]['a']
            confidence = int(best_score * 100)
            return f"{answer} (confidence: {confidence}%)"
        else:
            # Don't know answer - search the web if enabled
            if use_web and self.web_researcher:
                return self._search_and_learn_with_sources(question)
            return "I'm not sure about that. You can teach me by using the 'teach' command!"
    
    def _search_and_learn(self, question):
        """Search web and automatically learn from results (backward compatible)"""
        result = self._search_and_learn_with_sources(question)
        if isinstance(result, dict):
            return result['answer']
        return result
    
    def _search_and_learn_with_sources(self, question):
        """Search web and return answer with sources"""
        print(f"DEBUG: Searching web for: '{question}'")
        result = self.web_researcher.research_question(question)
        
        print(f"DEBUG: Got {len(result.get('sources', []))} sources")
        
        if result['sources']:
            # Extract just the answer without inline sources
            raw_answer = result.get('raw_answer', result['answer'])
            
            # Don't auto-save queries - they can get stale or wrong
            # Users can teach the AI manually if they want to save something
            
            return {
                'answer': f"🌐 {raw_answer}",
                'sources': result['sources']
            }
        return {'answer': result['answer'], 'sources': []}
    
    def learn_topic_from_web(self, topic):
        """Learn multiple facts about a topic from the web"""
        if not self.web_researcher:
            return "Web search not available."
        
        learned = self.web_researcher.auto_learn_from_web(topic, num_facts=5)
        for item in learned:
            self.add_knowledge(item['q'], item['a'])
        
        return f"Learned {len(learned)} facts about {topic} from the web!"
            
    def get_stats(self):
        return {
            'total_knowledge': len(self.knowledge_base),
            'vocabulary_size': len(self.vectorizer.get_feature_names_out()) if self.trained else 0,
            'trained': self.trained
        }