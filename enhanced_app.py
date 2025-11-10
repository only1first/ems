# enhanced_app.py - All advanced features combined
"""
Enhanced AI System with:
- Ollama (easy local LLMs)
- Chroma (vector memory)
- LangChain (conversation chains)
- Web search (privacy-focused)
- Gradio UI (simple and beautiful)

Setup:
1. Install Ollama from https://ollama.ai
2. Run: ollama pull phi3
3. pip install chromadb langchain langchain-community gradio
4. python enhanced_app.py
"""

import gradio as gr
from main_system import MyAISystem
import sys

# Fix encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Try to load advanced features
OLLAMA_AVAILABLE = False
CHROMA_AVAILABLE = False
LANGCHAIN_AVAILABLE = False

try:
    from ollama_integration import OllamaClient
    OLLAMA_AVAILABLE = True
    print("✅ Ollama integration loaded")
except:
    print("⚠️  Ollama not available - using web search only")

try:
    from chroma_memory import ChromaMemory
    CHROMA_AVAILABLE = True
    print("✅ Chroma vector database loaded")
except:
    print("⚠️  Chroma not available - using basic memory")

try:
    from langchain_integration import LangChainAI
    LANGCHAIN_AVAILABLE = True
    print("✅ LangChain loaded")
except:
    print("⚠️  LangChain not available")

# Initialize systems
ai_system = MyAISystem()
ollama_client = None
chroma_memory = None
langchain_ai = None

# Setup based on what's available
if OLLAMA_AVAILABLE:
    try:
        ollama_client = OllamaClient(model="phi3")
        if ollama_client.check_available():
            print("✅ Ollama is running!")
        else:
            print("⚠️  Ollama installed but not running")
            ollama_client = None
    except:
        ollama_client = None

if CHROMA_AVAILABLE:
    try:
        chroma_memory = ChromaMemory()
        print("✅ Vector memory initialized")
    except:
        chroma_memory = None

if LANGCHAIN_AVAILABLE and ollama_client:
    try:
        langchain_ai = LangChainAI()
        print("✅ LangChain AI ready")
    except:
        langchain_ai = None

def chat_interface(message, history):
    """Enhanced chat interface"""
    if not message.strip():
        return "Please type a message!"
    
    # Decide which backend to use
    use_ollama = ollama_client is not None
    use_langchain = langchain_ai is not None
    
    # Priority: LangChain > Ollama > Web Search
    if use_langchain:
        # Use LangChain (best - has memory and context)
        response = langchain_ai.chat(message)
        backend = "🦙 Ollama + LangChain"
    elif use_ollama:
        # Use Ollama directly
        response = ollama_client.chat(message)
        backend = "🦙 Ollama"
    else:
        # Fallback to web search system
        result = ai_system.process_request(message)
        response = result.get('response', '')
        backend = "🌐 Web Search"
    
    # Save to vector memory if available
    if chroma_memory:
        chroma_memory.add_conversation(message, response)
    
    # Add backend indicator
    response = f"{response}\n\n_Using: {backend}_"
    
    return response

# Create Gradio interface
demo = gr.ChatInterface(
    chat_interface,
    title="🚀 Enhanced AI Assistant",
    description=f"""
    Advanced AI with multiple backends:
    {'✅ Ollama (Local LLM)' if ollama_client else '❌ Ollama (not running)'}
    {'✅ Chroma (Vector Memory)' if chroma_memory else '❌ Chroma (not installed)'}
    {'✅ LangChain (Smart Chains)' if langchain_ai else '❌ LangChain (not installed)'}
    ✅ Web Search (Privacy-focused)
    
    Install missing features: See ADVANCED_FEATURES.md
    """,
    examples=[
        "What's the latest crypto news?",
        "Explain quantum computing",
        "Tell me about yourself",
        "What's 2+2?",
        "Generate a cat image"
    ]
)

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 ENHANCED AI SYSTEM")
    print("="*60)
    
    features = []
    if ollama_client: features.append("Ollama")
    if chroma_memory: features.append("Chroma")
    if langchain_ai: features.append("LangChain")
    features.append("Web Search")
    
    print(f"\n✅ Active features: {', '.join(features)}")
    print("\n📱 Opening interface in browser...")
    print("="*60 + "\n")
    
    demo.launch(share=False, server_name="0.0.0.0", server_port=7860)
