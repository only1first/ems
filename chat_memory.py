# chat_memory.py - SQLite memory for conversations
import sqlite3
import os
from datetime import datetime

class ChatMemory:
    def __init__(self, db_path="my_ai_memory.db"):
        self.db_path = db_path
        self.conn = None
        self.init_db()
    
    def init_db(self):
        """Initialize the database"""
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        c = self.conn.cursor()
        
        # Chat history table
        c.execute('''
        CREATE TABLE IF NOT EXISTS chat_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            user_message TEXT,
            ai_response TEXT,
            sources TEXT,
            feedback INTEGER DEFAULT 0,
            session_id TEXT
        )
        ''')
        
        # User preferences table
        c.execute('''
        CREATE TABLE IF NOT EXISTS user_preferences (
            key TEXT PRIMARY KEY,
            value TEXT
        )
        ''')
        
        self.conn.commit()
    
    def save_conversation(self, user_message, ai_response, sources=None, session_id="default"):
        """Save a conversation turn"""
        c = self.conn.cursor()
        timestamp = datetime.now().isoformat()
        sources_str = str(sources) if sources else None
        
        c.execute('''
        INSERT INTO chat_memory (timestamp, user_message, ai_response, sources, session_id)
        VALUES (?, ?, ?, ?, ?)
        ''', (timestamp, user_message, ai_response, sources_str, session_id))
        
        self.conn.commit()
        return c.lastrowid
    
    def get_recent_conversations(self, limit=10, session_id="default"):
        """Get recent conversation history"""
        c = self.conn.cursor()
        c.execute('''
        SELECT timestamp, user_message, ai_response
        FROM chat_memory
        WHERE session_id = ?
        ORDER BY timestamp DESC
        LIMIT ?
        ''', (session_id, limit))
        
        return c.fetchall()
    
    def get_context_summary(self, limit=5):
        """Get a summary of recent context for the AI"""
        recent = self.get_recent_conversations(limit)
        context = []
        for timestamp, user_msg, ai_resp in reversed(recent):
            context.append(f"User: {user_msg}")
            context.append(f"AI: {ai_resp}")
        return "\n".join(context)
    
    def mark_feedback(self, conversation_id, feedback):
        """Mark conversation as good (1) or bad (-1)"""
        c = self.conn.cursor()
        c.execute('''
        UPDATE chat_memory
        SET feedback = ?
        WHERE id = ?
        ''', (feedback, conversation_id))
        self.conn.commit()
    
    def get_good_conversations(self):
        """Get conversations marked as good for fine-tuning"""
        c = self.conn.cursor()
        c.execute('''
        SELECT user_message, ai_response
        FROM chat_memory
        WHERE feedback = 1
        ORDER BY timestamp DESC
        ''')
        return c.fetchall()
    
    def get_stats(self):
        """Get memory statistics"""
        c = self.conn.cursor()
        c.execute('SELECT COUNT(*) FROM chat_memory')
        total = c.fetchone()[0]
        
        c.execute('SELECT COUNT(*) FROM chat_memory WHERE feedback = 1')
        good = c.fetchone()[0]
        
        return {
            'total_conversations': total,
            'good_conversations': good
        }
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
