# phi3_model.py - Phi-3-mini integration (Lightweight alternative to Mistral)
# Phi-3-mini is much smaller and can run on CPU or modest GPUs!

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import os

class Phi3Model:
    """
    Phi-3-mini: Microsoft's lightweight model
    Advantages over Mistral-7B:
    - Much smaller (3.8B parameters vs 7B)
    - Can run on CPU with decent speed
    - Runs on 4GB+ RAM (vs 8GB+ VRAM)
    - No gating/authentication needed
    - Great for personal use
    """
    def __init__(self, model_name="microsoft/Phi-3-mini-4k-instruct"):
        self.model_name = model_name
        self.model = None
        self.tokenizer = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Using device: {self.device}")
        self.load_model()
    
    def load_model(self):
        """Load Phi-3-mini model"""
        print(f"🔄 Loading {self.model_name}...")
        print("💡 Phi-3-mini can run on CPU - this may take a moment...")
        
        try:
            # Load tokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(
                self.model_name,
                trust_remote_code=True
            )
            
            # Load model - with options for both GPU and CPU
            if self.device == "cuda":
                # GPU mode - use 4-bit quantization
                self.model = AutoModelForCausalLM.from_pretrained(
                    self.model_name,
                    device_map="auto",
                    torch_dtype=torch.float16,
                    load_in_4bit=True,
                    trust_remote_code=True
                )
                print("✅ Phi-3-mini loaded on GPU with 4-bit quantization!")
            else:
                # CPU mode - use full precision but smaller batch
                self.model = AutoModelForCausalLM.from_pretrained(
                    self.model_name,
                    torch_dtype=torch.float32,
                    trust_remote_code=True
                )
                self.model.to(self.device)
                print("✅ Phi-3-mini loaded on CPU!")
                print("⚠️  CPU inference will be slower but works without GPU")
            
        except Exception as e:
            print(f"❌ Failed to load Phi-3-mini: {e}")
            print("\n📝 To fix:")
            print("1. Install: pip install transformers torch accelerate")
            print("2. No authentication needed - Phi-3 is open!")
            raise
    
    def determine_response_length(self, prompt):
        """Intelligently determine response length based on question complexity"""
        p_lower = prompt.lower()
        
        # Short answers for simple questions
        if any(word in p_lower for word in ['who is', 'what is', 'when is', 'where is']) and len(prompt.split()) < 8:
            return 500  # Quick answer
        
        # Medium for explanations
        elif any(word in p_lower for word in ['how', 'why', 'explain', 'describe']):
            return 1000  # Detailed explanation
        
        # Long for comparisons, lists, comprehensive questions
        elif any(word in p_lower for word in ['compare', 'best', 'top', 'list', 'biggest', 'greatest', 'breakdown']):
            return 2000  # Comprehensive answer
        
        # Default
        return 800
    
    def generate_response(self, prompt, max_tokens=None, temperature=0.7):
        """Generate response using Phi-3-mini with adaptive length"""
        if not self.model or not self.tokenizer:
            return "Model not loaded"
        
        # Auto-determine length if not specified
        if max_tokens is None:
            max_tokens = self.determine_response_length(prompt)
            print(f"🎯 Using adaptive length: {max_tokens} tokens for this question")
        
        try:
            # Format prompt for Phi-3 instruction format
            formatted_prompt = f"<|user|>\n{prompt}<|end|>\n<|assistant|>\n"
            
            # Prepare input
            inputs = self.tokenizer(formatted_prompt, return_tensors="pt").to(self.device)
            
            # Generate
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=max_tokens,
                    temperature=temperature,
                    do_sample=True,
                    top_p=0.9,
                    pad_token_id=self.tokenizer.eos_token_id
                )
            
            # Decode
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Extract just the assistant's response
            if "<|assistant|>" in response:
                response = response.split("<|assistant|>")[-1].strip()
            
            # Remove the prompt if it's still there
            if prompt in response:
                response = response.replace(prompt, "").strip()
            
            return response
            
        except Exception as e:
            return f"Error generating response: {e}"
    
    def chat(self, message, context=None):
        """Simple chat interface"""
        if context:
            prompt = f"Previous context: {context}\n\nUser: {message}\nAssistant:"
        else:
            prompt = message
        
        return self.generate_response(prompt)

# Test function
def test_phi3():
    """Test Phi-3-mini model"""
    print("Testing Phi-3-mini...")
    model = Phi3Model()
    
    questions = [
        "What is artificial intelligence?",
        "Tell me a fun fact about space",
        "How do I learn programming?"
    ]
    
    for q in questions:
        print(f"\n❓ {q}")
        response = model.generate_response(q, max_tokens=100)
        print(f"🤖 {response}")

if __name__ == "__main__":
    test_phi3()
