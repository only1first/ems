# llm_model.py - OPTIONAL Mistral-7B integration
# WARNING: Requires NVIDIA GPU with 8GB+ VRAM and Hugging Face authentication

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import os

class MistralModel:
    """
    Optional LLM backend using Mistral-7B
    Only use if you have:
    1. NVIDIA GPU with 8GB+ VRAM
    2. Hugging Face account with Mistral access
    3. Logged in with: huggingface-cli login
    """
    def __init__(self, model_name="mistralai/Mistral-7B-Instruct-v0.1"):
        self.model_name = model_name
        self.model = None
        self.tokenizer = None
        self.load_model()
    
    def load_model(self):
        """Load Mistral model with 4-bit quantization"""
        print(f"🔄 Loading {self.model_name}...")
        print("⚠️  This requires GPU and Hugging Face authentication!")
        
        try:
            # Load tokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            
            # Load model with 4-bit quantization to save VRAM
            self.model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                load_in_4bit=True,  # Reduces VRAM usage
                device_map="auto",  # Automatically place on GPU
                torch_dtype=torch.float16,
                trust_remote_code=True
            )
            
            print("✅ Mistral model loaded successfully!")
            
        except Exception as e:
            print(f"❌ Failed to load Mistral: {e}")
            print("\n📝 To fix:")
            print("1. Install: pip install transformers accelerate bitsandbytes")
            print("2. Login: huggingface-cli login")
            print("3. Request access: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1")
            raise
    
    def determine_response_length(self, prompt):
        """Intelligently determine response length based on question complexity"""
        p_lower = prompt.lower()
        
        if any(word in p_lower for word in ['who is', 'what is', 'when is', 'where is']) and len(prompt.split()) < 8:
            return 500
        elif any(word in p_lower for word in ['how', 'why', 'explain', 'describe']):
            return 1000
        elif any(word in p_lower for word in ['compare', 'best', 'top', 'list', 'biggest', 'greatest']):
            return 2000
        return 800
    
    def generate_response(self, prompt, max_tokens=None, temperature=0.7):
        """Generate response using Mistral with adaptive length"""
        if not self.model or not self.tokenizer:
            return "Model not loaded"
        
        if max_tokens is None:
            max_tokens = self.determine_response_length(prompt)
        
        try:
            # Prepare input
            inputs = self.tokenizer(prompt, return_tensors="pt").to("cuda")
            
            # Generate
            with torch.no_grad():
                outputs = self.model.generate(
                    **inputs,
                    max_new_tokens=max_tokens,
                    temperature=temperature,
                    do_sample=True,
                    top_p=0.95
                )
            
            # Decode
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Remove the prompt from response
            if prompt in response:
                response = response.replace(prompt, "").strip()
            
            return response
            
        except Exception as e:
            return f"Error generating response: {e}"

# Example usage (commented out - uncomment only if you have GPU):
"""
if __name__ == "__main__":
    # Test the model
    mistral = MistralModel()
    response = mistral.generate_response("What is artificial intelligence?")
    print(response)
"""
