# gradio_app.py - Alternative Gradio interface
# Optional: Run this instead of app.py for a simpler interface

import gradio as gr
from main_system import MyAISystem
from chat_memory import ChatMemory

# Initialize
ai_system = MyAISystem()
chat_memory = ChatMemory()

def chat_interface(message, history):
    """Process chat message"""
    if not message.strip():
        return "Please type a message!"
    
    # Process with AI
    result = ai_system.process_request(message)
    response = result.get('response', '')
    
    # Get sources
    sources = []
    if hasattr(ai_system, 'conversational_ai') and ai_system.conversational_ai:
        sources = ai_system.conversational_ai.last_sources
    
    # Save to memory
    chat_memory.save_conversation(message, response, sources)
    
    # Add sources info if available
    if sources:
        response += f"\n\n💡 {len(sources)} sources available"
    
    return response

# Create Gradio interface
demo = gr.ChatInterface(
    chat_interface,
    title="🤖 Your Personal AI Assistant",
    description="Privacy-focused AI with web search, learning, and memory",
    examples=[
        "What's the latest crypto news?",
        "What countries speak Spanish?",
        "Tell me about artificial intelligence",
        "I love you",
        "How are you doing?"
    ]
)

if __name__ == "__main__":
    print("🚀 Starting Gradio interface...")
    print("📱 Interface will open in your browser automatically")
    demo.launch(share=False, server_name="0.0.0.0", server_port=7860)
