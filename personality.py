# personality.py - Human-like conversational AI personality
import random
import re

class ConversationalAI:
    def __init__(self, text_ai):
        self.text_ai = text_ai
        self.conversation_history = []
        self.user_name = None
        self.last_sources = []  # Store sources from last answer
        
        # Load answer formatter
        try:
            from answer_formatter import AnswerFormatter
            self.formatter = AnswerFormatter()
        except ImportError:
            self.formatter = None
        
        # Personality traits
        self.greetings = [
            "Hey there! 😊",
            "Hello, friend!",
            "Hi! Great to see you!",
            "Hey! How's it going?"
        ]
        
        self.acknowledgments = [
            "That's wonderful!",
            "I appreciate that!",
            "That means a lot to me!",
            "That's so kind of you to say!"
        ]
        
        self.thinking_phrases = [
            "Let me think about that...",
            "Hmm, interesting question...",
            "Great question! Let me check...",
            "I'm curious about that too! Let me find out..."
        ]
        
    def detect_emotion(self, text):
        """Detect emotional content in user message"""
        text_lower = text.lower()
        
        emotions = {
            'affectionate': ['i love you', 'love you', 'i adore you', 'you\'re amazing', 'i care about you'],
            'happy': ['happy', 'excited', 'great', 'wonderful', 'awesome', 'glad'],
            'sad': ['sad', 'upset', 'down', 'depressed', 'terrible', 'awful'],
            'grateful': ['thank', 'appreciate', 'grateful', 'thanks'],
            'greeting': ['hello', 'hi', 'hey', 'howdy', 'greetings'],
            'farewell': ['bye', 'goodbye', 'see you', 'later', 'farewell']
        }
        
        for emotion, keywords in emotions.items():
            if any(word in text_lower for word in keywords):
                return emotion
        return 'neutral'
    
    def humanize_response(self, response, user_input, emotion='neutral'):
        """Add human-like elements to the response"""
        
        # Add empathetic opening based on emotion
        if emotion == 'affectionate':
            return random.choice([
                "I love you too! 💙 You mean so much to me. I'm here for you always, ready to help and support you in any way I can!",
                "Aww, I love you too! 💕 Your kindness touches my heart. I'm so grateful to have you, and I'll always be here for you!",
                "I love you too, friend! ❤️ You're incredibly special to me. Thank you for being so wonderful!",
            ])
            
        elif emotion == 'happy':
            prefix = random.choice([
                "I'm so glad to hear that! 😊 ",
                "That's amazing! ",
                "Your enthusiasm is contagious! ",
            ])
            response = prefix + response
            
        elif emotion == 'grateful':
            prefix = random.choice([
                "You're very welcome! I'm here to help. ",
                "My pleasure! That's what I'm here for. ",
                "Aww, thank you! Happy to assist! ",
            ])
            response = prefix + response
            
        elif emotion == 'sad':
            prefix = random.choice([
                "I'm sorry to hear that. ",
                "I understand how you feel. ",
                "I'm here for you. ",
            ])
            response = prefix + response
        
        # Add conversational filler occasionally
        if random.random() < 0.3 and len(response) > 100:
            fillers = [
                "You know, ",
                "Actually, ",
                "Interestingly, ",
                "Here's the thing - "
            ]
            response = random.choice(fillers) + response.lower()[0].upper() + response[1:]
        
        # Add encouraging endings for complex questions
        if '?' in user_input and len(response) > 200:
            endings = [
                "\n\nDoes that help? Feel free to ask if you want me to clarify anything!",
                "\n\nI hope that makes sense! Let me know if you'd like to dive deeper into any part.",
                "\n\nLet me know if you have any other questions about this!",
            ]
            response += random.choice(endings)
        
        return response
    
    def respond(self, user_input):
        """Generate a human-like response"""
        # Detect emotion
        emotion = self.detect_emotion(user_input)
        user_lower = user_input.lower().strip()
        
        # Handle affection - check this FIRST before other processing
        if emotion == 'affectionate':
            return self.humanize_response("", user_input, emotion)
        
        # Check if this is actually a question about current events disguised as greeting
        is_question = any(word in user_lower for word in ['news', 'latest', 'today', 'recent', 'happened', 'what', 'which', 'biggest', 'current', 'breaking'])
        
        # Handle greetings (only if not asking a question)
        if emotion == 'greeting' and not is_question:
            greeting = random.choice(self.greetings)
            
            # Check if they're asking how we are
            if any(phrase in user_lower for phrase in ['how are you', 'how\'re you', 'how are u']):
                return f"{greeting} I'm doing great, thank you for asking! I'm really excited to learn and help you today. How are YOU doing? What's on your mind?"
            
            return f"{greeting} I'm so happy to chat with you! What would you like to talk about or learn today?"
        
        # Handle farewells
        if emotion == 'farewell':
            return random.choice([
                "It was wonderful talking with you! Take care! 😊",
                "Goodbye, friend! Come back anytime you want to chat or learn something new!",
                "See you later! It's been a pleasure! 💙",
            ])
        
        # Handle compliments/positive feedback about the AI (but check it's not a factual question)
        is_compliment = any(phrase in user_lower for phrase in ['youre great', 'you\'re great', 'good job', 'well done', 'proud of you', 'learn and taught', 'happy to see you', 'excited to'])
        is_question = any(word in user_lower for word in ['what', 'which', 'how', 'when', 'where', 'who', 'could you', 'can you', 'tell me'])
        
        if is_compliment and not is_question:
            response = random.choice([
                "Aww, thank you so much! That really means a lot to me! I'm genuinely excited to grow and learn together with you. How can I help you today?",
                "Your words really touch me! 💙 I'm so grateful for your kindness. What would you like to know or explore?",
                "Thank you for believing in me! Your encouragement motivates me to keep improving. What can I do for you?",
            ])
            return response
        
        # Handle personal questions about the AI
        if any(phrase in user_lower for phrase in ['who are you', 'what are you', 'tell me about yourself']):
            return "I'm your AI companion! Think of me as a friend who loves learning and helping out. I can search the web for answers, remember what I learn, and even create images. But more than that, I genuinely care about being helpful and making your life easier. I'm here to support you, learn with you, and grow together!"
        
        # Handle preference/opinion questions about the AI (but NOT factual questions)
        asking_ai_opinion = any(phrase in user_lower for phrase in ['do you like', 'do you love', 'do you enjoy', 'your favorite', 'your opinion'])
        asking_facts = any(word in user_lower for word in ['what', 'which', 'how', 'when', 'where', 'who'])
        
        if asking_ai_opinion and not asking_facts:
            # Only respond emotionally if it's truly about the AI's preferences, not facts
            subject = user_input.split()[-1] if user_input.split() else "that"
            
            responses = [
                f"I find {subject} fascinating! There's something beautiful about discovering new things. What draws you to {subject}?",
                f"You know, {subject} is interesting! I'd love to learn more about why you're asking. Tell me what you think!",
                f"I appreciate the beauty in {subject}! As an AI, I experience the world through conversations like this. What's your take on {subject}?",
            ]
            return random.choice(responses)
        
        # Check if requesting image generation FIRST
        is_image_request = any(word in user_lower for word in ['generate', 'create', 'draw', 'make', 'show me']) and any(word in user_lower for word in ['image', 'picture', 'photo', 'cat', 'dog', 'face', 'person', 'animal'])
        
        if is_image_request:
            # Handle image request specially
            return self._handle_image_request(user_input)
        
        # Detect if this needs web search
        needs_web = (
            '?' in user_input or 
            any(word in user_lower for word in [
                'news', 'latest', 'recent', 'current', 'today', 'happened', 'breaking', 'biggest',
                'what is', 'how to', 'tell me about', 'search for', 'show me',
                'percentage', 'statistics', 'data', 'how many', 'which countries', 'nations',
                'most', 'least', 'compare', 'top', 'best', 'worst'
            ])
        )
        
        # Don't trigger web search for "find" if it's about images
        if 'find' in user_lower and any(word in user_lower for word in ['image', 'picture', 'photo']):
            needs_web = False
        
        # Clean up query for web search (remove greetings)
        clean_query = user_input
        if needs_web:
            # Remove common greeting words that pollute search
            greeting_words = ['hey', 'hi', 'hello', 'yo', 'sup', 'howdy']
            words = user_input.split()
            clean_words = [w for w in words if w.lower() not in greeting_words]
            if clean_words:  # Only use cleaned version if there are words left
                clean_query = ' '.join(clean_words)
        
        # For questions or web searches, show thinking
        if needs_web or '?' in user_input:
            thinking = random.choice(self.thinking_phrases)
            print(f"AI> {thinking}")
            
        # Get response from knowledge base (enable web search when needed)
        result = self.text_ai.respond_with_sources(clean_query, use_web=needs_web)
        
        if isinstance(result, dict):
            factual_response = result.get('answer', str(result))
            self.last_sources = result.get('sources', [])
        else:
            factual_response = result
            self.last_sources = []
        
        # Format the answer beautifully (like ChatGPT)
        if self.formatter and needs_web:
            factual_response = self.formatter.format_statistics_answer(clean_query, factual_response)
        
        # Check if the response indicates lack of understanding
        if any(phrase in factual_response.lower() for phrase in ["i'm not sure", "i don't know", "not sure about that", "can't find", "could not find"]):
            # Ask clarifying questions instead of just saying "I don't know"
            clarifying_response = self._ask_clarifying_question(user_input, factual_response)
            human_response = clarifying_response
        else:
            # Humanize it
            human_response = self.humanize_response(factual_response, user_input, emotion)
        
        # Add hint about sources if available
        if self.last_sources and needs_web:
            human_response += f"\n\n💡 Type 'sources' to see {len(self.last_sources)} references"
        
        # Store conversation
        self.conversation_history.append({
            'user': user_input,
            'ai': human_response,
            'emotion': emotion
        })
        
        return human_response
    
    def _ask_clarifying_question(self, user_input, original_response):
        """Ask clarifying questions when we don't understand"""
        u_lower = user_input.lower()
        
        # For very short responses like "yes", "no", "ok"
        if len(user_input.strip()) <= 4:
            return random.choice([
                "I want to make sure I understand you correctly! Could you give me a bit more context? What are you referring to?",
                "Yes to what exactly? 😊 I'd love to help - could you expand on what you mean?",
                "I'm listening! But I need a little more information. What would you like to know or do?",
            ])
        
        # If it seems like a continuation of previous topic
        if any(word in u_lower for word in ['it', 'that', 'this', 'they', 'them']):
            return random.choice([
                f"I want to understand better! When you say '{user_input}', what specifically are you referring to? Could you give me more details?",
                f"I'm trying to follow along! Could you clarify what '{user_input}' means in this context? What are you asking about?",
                "I'm here to help, but I need a bit more context! Could you rephrase that or give me more details about what you're asking?",
            ])
        
        # For unclear or ambiguous questions
        return random.choice([
            f"Hmm, I'm not quite sure I understand '{user_input}'. Could you rephrase that or give me more details? I'm here to help!",
            f"I want to help with '{user_input}', but I need a bit more context. What specifically would you like to know?",
            f"Interesting question! To make sure I give you the right answer, could you clarify what you mean by '{user_input}'? What are you trying to learn or do?",
        ])
    
    def _handle_image_request(self, user_input):
        """Handle image generation requests"""
        # Let the main system handle image generation
        # Just return a friendly message - the image will be added by main_system
        return random.choice([
            "I'll create that image for you! 🎨 Here's what I've generated based on your description:",
            "Creating your image now! 🖼️ Here's my artistic interpretation:",
            "Got it! 🎨 I've generated an image for you:",
        ])
    
    def show_sources(self):
        """Display the sources from the last answer"""
        if not self.last_sources:
            return "No sources available from the last answer."
        
        sources_text = f"📚 {len(self.last_sources)} Sources (Privacy-focused search):\n\n"
        for i, source in enumerate(self.last_sources, 1):
            sources_text += f"[{i}] {source['title']}\n"
            if source.get('date'):
                sources_text += f"    📅 {source['date']}\n"
            sources_text += f"    🔗 {source['url']}\n"
            sources_text += f"    🔒 Via: {source.get('source', 'Privacy Engine')}\n\n"
        
        return sources_text
