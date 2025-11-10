# mark_good_conversations.py - Mark conversations as good for training
import sqlite3

def view_recent_conversations(limit=10):
    """View recent conversations to decide which are good"""
    conn = sqlite3.connect("my_ai_memory.db")
    c = conn.cursor()
    
    c.execute('''
    SELECT id, timestamp, user_message, ai_response, feedback
    FROM chat_memory
    ORDER BY timestamp DESC
    LIMIT ?
    ''', (limit,))
    
    conversations = c.fetchall()
    conn.close()
    
    print("\n" + "="*80)
    print("RECENT CONVERSATIONS")
    print("="*80 + "\n")
    
    for conv_id, timestamp, user_msg, ai_resp, feedback in conversations:
        feedback_str = "⭐ GOOD" if feedback == 1 else "❌ BAD" if feedback == -1 else "⚪ NEUTRAL"
        
        print(f"ID: {conv_id} | {timestamp} | {feedback_str}")
        print(f"User: {user_msg[:80]}...")
        print(f"AI: {ai_resp[:80]}...")
        print("-" * 80)
    
    return conversations

def mark_as_good(conversation_ids):
    """Mark conversations as good (feedback = 1)"""
    conn = sqlite3.connect("my_ai_memory.db")
    c = conn.cursor()
    
    for conv_id in conversation_ids:
        c.execute("UPDATE chat_memory SET feedback = 1 WHERE id = ?", (conv_id,))
    
    conn.commit()
    conn.close()
    print(f"✅ Marked {len(conversation_ids)} conversations as GOOD for training")

def mark_as_bad(conversation_ids):
    """Mark conversations as bad (feedback = -1)"""
    conn = sqlite3.connect("my_ai_memory.db")
    c = conn.cursor()
    
    for conv_id in conversation_ids:
        c.execute("UPDATE chat_memory SET feedback = -1 WHERE id = ?", (conv_id,))
    
    conn.commit()
    conn.close()
    print(f"✅ Marked {len(conversation_ids)} conversations as BAD (won't be used)")

if __name__ == "__main__":
    print("""
╔════════════════════════════════════════════════╗
║   Mark Good Conversations for Training         ║
╚════════════════════════════════════════════════╝

This helps prepare data for fine-tuning Phi-3-mini!
    """)
    
    while True:
        print("\nWhat would you like to do?")
        print("1. View recent conversations")
        print("2. Mark conversation(s) as GOOD")
        print("3. Mark conversation(s) as BAD")
        print("4. View statistics")
        print("5. Exit")
        
        choice = input("\nChoice (1-5): ").strip()
        
        if choice == "1":
            limit = input("How many to show? (default 10): ").strip()
            limit = int(limit) if limit else 10
            view_recent_conversations(limit)
            
        elif choice == "2":
            ids_str = input("Enter conversation IDs to mark as GOOD (comma separated): ")
            ids = [int(x.strip()) for x in ids_str.split(",")]
            mark_as_good(ids)
            
        elif choice == "3":
            ids_str = input("Enter conversation IDs to mark as BAD (comma separated): ")
            ids = [int(x.strip()) for x in ids_str.split(",")]
            mark_as_bad(ids)
            
        elif choice == "4":
            conn = sqlite3.connect("my_ai_memory.db")
            c = conn.cursor()
            
            c.execute("SELECT COUNT(*) FROM chat_memory")
            total = c.fetchone()[0]
            
            c.execute("SELECT COUNT(*) FROM chat_memory WHERE feedback = 1")
            good = c.fetchone()[0]
            
            c.execute("SELECT COUNT(*) FROM chat_memory WHERE feedback = -1")
            bad = c.fetchone()[0]
            
            conn.close()
            
            print(f"\n📊 Statistics:")
            print(f"   Total conversations: {total}")
            print(f"   ⭐ Good (for training): {good}")
            print(f"   ❌ Bad (excluded): {bad}")
            print(f"   ⚪ Neutral: {total - good - bad}")
            
        elif choice == "5":
            print("Goodbye!")
            break
