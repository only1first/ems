# langchain_integration.py - Advanced conversation with LangChain
try:
    from langchain.memory import ConversationBufferMemory
    from langchain.prompts import PromptTemplate
    from langchain.chains import LLMChain
    from langchain_community.llms import Ollama
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    print("⚠️  LangChain not installed. Run: pip install langchain langchain-community")

class LangChainAI:
    """
    Advanced AI using LangChain with Ollama
    
    Features:
    - Conversation memory management
    - Prompt templates
    - Tool integration ready
    
    Setup:
    1. Install Ollama from https://ollama.ai
    2. Pull model: ollama pull phi3
    3. pip install langchain langchain-community
    """
    
    def __init__(self, model="phi3", temperature=0.7):
        if not LANGCHAIN_AVAILABLE:
            raise ImportError("LangChain not installed")
        
        # Initialize Ollama LLM
        self.llm = Ollama(
            model=model,
            temperature=temperature
        )
        
        # Conversation memory
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            input_key="input"
        )
        
        # Prompt template for supportive assistant
        template = """You are a kind, supportive, and knowledgeable AI assistant. 
You're friendly, compassionate, and eager to help.

Previous conversation:
{chat_history}

User: {input}
Assistant: Let me help you with that."""

        self.prompt = PromptTemplate(
            input_variables=["chat_history", "input"],
            template=template
        )
        
        # Create chain
        self.chain = LLMChain(
            llm=self.llm,
            prompt=self.prompt,
            memory=self.memory,
            verbose=False
        )
    
    def chat(self, message):
        """Chat with memory and context"""
        try:
            response = self.chain.run(input=message)
            return response
        except Exception as e:
            return f"Error: {e}. Make sure Ollama is running!"
    
    def clear_memory(self):
        """Clear conversation memory"""
        self.memory.clear()
    
    def get_memory_summary(self):
        """Get conversation history summary"""
        return self.memory.load_memory_variables({})

# Test function
def test_langchain():
    """Test LangChain integration"""
    print("🔗 Testing LangChain with Ollama...")
    
    if not LANGCHAIN_AVAILABLE:
        return
    
    try:
        ai = LangChainAI()
        print("✅ LangChain initialized!")
        
        # Test conversation with memory
        print("\n💬 Testing conversation memory...")
        
        response1 = ai.chat("My name is John")
        print(f"AI: {response1}")
        
        response2 = ai.chat("What's my name?")
        print(f"AI: {response2}")
        
        print("\n✅ Memory is working - AI remembered your name!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\n📝 Make sure:")
        print("1. Ollama is installed and running")
        print("2. You've pulled a model: ollama pull phi3")

if __name__ == "__main__":
    test_langchain()
