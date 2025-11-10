# data_collector.py - Build your own dataset
import requests
from bs4 import BeautifulSoup
import json

class DataCollector:
    def collect_qa_data(self):
        # Collect free Q&A data from websites
        qa_pairs = []
        
        # Simple manual data (you can expand this)
        manual_data = [
            {"q": "what is your name", "a": "I'm your personal AI assistant"},
            {"q": "what can you do", "a": "I can answer questions and generate images"},
            {"q": "create a face", "a": "I'll generate a face image for you"},
            {"q": "make a person", "a": "I can create simple person images"},
            {"q": "hello", "a": "Hello! How can I help you today?"},
            {"q": "how are you", "a": "I'm functioning well, thank you!"}
        ]
        
        return manual_data
    
    def collect_image_descriptions(self):
        # Collect face descriptions for training
        descriptions = [
            "young man smiling",
            "woman with long hair", 
            "old person with glasses",
            "child laughing",
            "business person professional"
        ]
        return descriptions