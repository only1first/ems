# chroma_memory.py - Vector database for semantic memory
try:
    import chromadb
    from chromadb.config import Settings
    CHROMA_AVAILABLE = True
except ImportError:
    CHROMA_AVAILABLE = False
    print("⚠️  Chroma not installed. Run: pip install chromadb")

import uuid
from datetime import datetime

class ChromaMemory:
    """
    Vector database for intelligent conversation memory
    Better than SQLite for finding similar conversations
    
    Setup: pip install chromadb
    """
    
    def __init__(self, persist_directory="./chroma_db"):
        if not CHROMA_AVAILABLE:
            raise ImportError("chromadb not installed")
        
        self.client = chromadb.Client(Settings(
            persist_directory=persist_directory,
            anonymized_telemetry=False
        ))
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name="conversations",
            metadata={"description": "AI conversation memory"}
        )
    
    def add_conversation(self, user_message, ai_response, metadata=None):
        """Add conversation with automatic embedding"""
        conv_id = str(uuid.uuid4())
        
        # Combine for better semantic search
        combined_text = f"User: {user_message}\nAI: {ai_response}"
        
        # Prepare metadata
        meta = {
            'timestamp': datetime.now().isoformat(),
            'user_message': user_message,
            'ai_response': ai_response,
            'feedback': 0
        }
        if metadata:
            meta.update(metadata)
        
        # Add to collection (automatic embedding)
        self.collection.add(
            documents=[combined_text],
            metadatas=[meta],
            ids=[conv_id]
        )
        
        return conv_id
    
    def search_similar(self, query, n_results=5):
        """Find similar conversations"""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        conversations = []
        if results['documents']:
            for i, doc in enumerate(results['documents'][0]):
                meta = results['metadatas'][0][i]
                conversations.append({
                    'user_message': meta['user_message'],
                    'ai_response': meta['ai_response'],
                    'timestamp': meta['timestamp'],
                    'similarity': results['distances'][0][i] if 'distances' in results else 0
                })
        
        return conversations
    
    def get_context(self, current_query, n_results=3):
        """Get relevant context from past conversations"""
        similar = self.search_similar(current_query, n_results)
        
        if not similar:
            return ""
        
        context_parts = []
        for conv in similar:
            context_parts.append(f"Previous: User asked '{conv['user_message']}', I said '{conv['ai_response'][:100]}...'")
        
        return "\n".join(context_parts)
    
    def mark_feedback(self, conv_id, feedback):
        """Update feedback for a conversation"""
        self.collection.update(
            ids=[conv_id],
            metadatas=[{'feedback': feedback}]
        )
    
    def get_stats(self):
        """Get memory statistics"""
        return {
            'total_conversations': self.collection.count(),
            'backend': 'ChromaDB (Vector)',
            'semantic_search': True
        }

# Test function
def test_chroma():
    """Test Chroma vector database"""
    print("🧪 Testing Chroma Vector Database...")
    
    if not CHROMA_AVAILABLE:
        return
    
    # Create instance
    memory = ChromaMemory()
    
    # Add test conversations
    print("\n📝 Adding test conversations...")
    memory.add_conversation("What is AI?", "AI is artificial intelligence...")
    memory.add_conversation("How does ML work?", "Machine learning uses algorithms...")
    memory.add_conversation("Tell me about neural networks", "Neural networks are...")
    
    # Search
    print("\n🔍 Searching for similar conversations...")
    results = memory.search_similar("What is machine learning?", n_results=2)
    
    for i, conv in enumerate(results, 1):
        print(f"\n{i}. User: {conv['user_message']}")
        print(f"   AI: {conv['ai_response'][:60]}...")
    
    print(f"\n✅ Chroma is working! {memory.get_stats()}")

if __name__ == "__main__":
    test_chroma()
