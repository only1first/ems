# ollama_integration.py - Easy local LLM hosting with Ollama
import requests
import json

class OllamaClient:
    """
    Connect to Ollama for easy local LLM hosting
    
    Setup:
    1. Download Ollama from https://ollama.ai
    2. Install it
    3. Run: ollama pull phi3
    4. Use this class!
    
    Supported models: phi3, llama3, mistral, gemma, qwen, etc.
    """
    
    def __init__(self, base_url="http://localhost:11434", model="phi3"):
        self.base_url = base_url
        self.model = model
        self.conversation_history = []
        
    def check_available(self):
        """Check if Ollama is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            return response.status_code == 200
        except:
            return False
    
    def list_models(self):
        """List available models"""
        try:
            response = requests.get(f"{self.base_url}/api/tags")
            data = response.json()
            return [model['name'] for model in data.get('models', [])]
        except Exception as e:
            print(f"Error listing models: {e}")
            return []
    
    def generate(self, prompt, stream=False, temperature=0.7, max_tokens=None):
        """Generate response using Ollama"""
        
        # Determine appropriate length
        if max_tokens is None:
            max_tokens = self._determine_length(prompt)
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": stream,
            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            }
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=120
            )
            
            if stream:
                return response.iter_lines()
            else:
                data = response.json()
                return data.get('response', '')
                
        except Exception as e:
            return f"Error: {e}. Is Ollama running?"
    
    def chat(self, message, use_history=True):
        """Chat with conversation history"""
        
        # Build context from history
        if use_history and self.conversation_history:
            context = "\n".join([
                f"User: {msg['user']}\nAssistant: {msg['assistant']}"
                for msg in self.conversation_history[-5:]  # Last 5 exchanges
            ])
            prompt = f"{context}\n\nUser: {message}\nAssistant:"
        else:
            prompt = message
        
        # Generate response
        response = self.generate(prompt)
        
        # Save to history
        self.conversation_history.append({
            'user': message,
            'assistant': response
        })
        
        return response
    
    def _determine_length(self, prompt):
        """Intelligently determine response length"""
        p_lower = prompt.lower()
        
        if any(word in p_lower for word in ['who is', 'what is', 'define']) and len(prompt.split()) < 10:
            return 500
        elif any(word in p_lower for word in ['explain', 'how', 'why', 'describe']):
            return 1000
        elif any(word in p_lower for word in ['compare', 'list', 'best', 'top', 'comprehensive']):
            return 2000
        return 800
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []

# Test function
def test_ollama():
    """Test Ollama connection"""
    client = OllamaClient()
    
    print("🦙 Testing Ollama connection...")
    
    if not client.check_available():
        print("❌ Ollama is not running!")
        print("\n📝 To fix:")
        print("1. Download Ollama from https://ollama.ai")
        print("2. Install it")
        print("3. Open terminal and run: ollama pull phi3")
        print("4. Ollama runs automatically after install")
        return
    
    print("✅ Ollama is running!")
    
    models = client.list_models()
    print(f"\n📦 Available models: {', '.join(models) if models else 'None'}")
    
    if not models:
        print("\n💡 Pull a model first: ollama pull phi3")
        return
    
    print(f"\n🧪 Testing with model: {client.model}")
    response = client.generate("What is 2+2? Answer briefly.")
    print(f"Response: {response}")

if __name__ == "__main__":
    test_ollama()
