# trainer.py - Fine-tune Phi-3-mini with LoRA on your conversations
# This uses PEFT (Parameter-Efficient Fine-Tuning) to customize the model

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments, Trainer
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
from datasets import Dataset
import sqlite3
import os

class Phi3Trainer:
    """Train Phi-3-mini on your personal conversations using LoRA"""
    
    def __init__(self, db_path="my_ai_memory.db"):
        self.db_path = db_path
        self.model_name = "microsoft/Phi-3-mini-4k-instruct"
        self.output_dir = "my_ai_phi3_lora"
        
    def load_training_data(self, min_feedback=1):
        """Load good conversations from database"""
        print(f"📚 Loading training data from {self.db_path}...")
        
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        
        # Get conversations marked as good (feedback = 1)
        c.execute('''
        SELECT user_message, ai_response 
        FROM chat_memory 
        WHERE feedback >= ?
        ORDER BY timestamp DESC
        ''', (min_feedback,))
        
        data = c.fetchall()
        conn.close()
        
        if len(data) == 0:
            print("⚠️  No training data found!")
            print("💡 Mark conversations as 'good' by adding feedback in the database")
            return None
        
        print(f"✓ Found {len(data)} conversations for training")
        
        # Format for Phi-3 instruction format
        formatted_data = []
        for user_msg, ai_resp in data:
            formatted_data.append({
                'text': f"<|user|>\n{user_msg}<|end|>\n<|assistant|>\n{ai_resp}<|end|>"
            })
        
        return Dataset.from_list(formatted_data)
    
    def setup_lora_model(self):
        """Load Phi-3 and configure LoRA"""
        print(f"🔧 Loading {self.model_name}...")
        
        # Load tokenizer
        tokenizer = AutoTokenizer.from_pretrained(self.model_name, trust_remote_code=True)
        
        # Load model with 4-bit quantization
        model = AutoModelForCausalLM.from_pretrained(
            self.model_name,
            load_in_4bit=True,
            device_map="auto",
            torch_dtype=torch.float16,
            trust_remote_code=True
        )
        
        # Prepare for training
        model = prepare_model_for_kbit_training(model)
        
        # Configure LoRA
        lora_config = LoraConfig(
            r=16,  # Rank - higher = more parameters but better quality
            lora_alpha=32,  # Scaling factor
            target_modules=["q_proj", "v_proj", "k_proj", "o_proj"],  # Which layers to adapt
            lora_dropout=0.05,
            bias="none",
            task_type="CAUSAL_LM"
        )
        
        # Apply LoRA
        model = get_peft_model(model, lora_config)
        
        print("✓ LoRA configured successfully!")
        model.print_trainable_parameters()
        
        return model, tokenizer
    
    def train(self, num_epochs=3, batch_size=1, learning_rate=2e-4):
        """Train the model on your conversations"""
        print("\n🚀 Starting training...")
        
        # Load data
        dataset = self.load_training_data()
        if dataset is None:
            return False
        
        # Setup model
        model, tokenizer = self.setup_lora_model()
        
        # Training arguments
        training_args = TrainingArguments(
            output_dir=self.output_dir,
            num_train_epochs=num_epochs,
            per_device_train_batch_size=batch_size,
            learning_rate=learning_rate,
            fp16=True,
            logging_steps=10,
            save_strategy="epoch",
            report_to="none"
        )
        
        # Create trainer
        trainer = Trainer(
            model=model,
            args=training_args,
            train_dataset=dataset,
            tokenizer=tokenizer
        )
        
        # Train!
        print(f"\n📖 Training for {num_epochs} epochs...")
        trainer.train()
        
        # Save
        print(f"\n💾 Saving trained model to {self.output_dir}")
        model.save_pretrained(self.output_dir)
        tokenizer.save_pretrained(self.output_dir)
        
        print("✅ Training complete!")
        print(f"📁 Model saved to: {self.output_dir}")
        print("\n💡 To use your trained model, update phi3_model.py to load from this directory")
        
        return True

def mark_conversations_as_good(conversation_ids):
    """Helper to mark conversations as good for training"""
    conn = sqlite3.connect("my_ai_memory.db")
    c = conn.cursor()
    
    for conv_id in conversation_ids:
        c.execute("UPDATE chat_memory SET feedback = 1 WHERE id = ?", (conv_id,))
    
    conn.commit()
    conn.close()
    print(f"✓ Marked {len(conversation_ids)} conversations as good for training")

if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════╗
║     Phi-3 Mini - Personal Fine-Tuning with LoRA      ║
╚══════════════════════════════════════════════════════╝

This script trains Phi-3-mini on YOUR conversations!

Requirements:
1. GPU with 4GB+ VRAM (or CPU with patience)
2. Conversations marked as 'good' in database
3. pip install transformers peft datasets accelerate bitsandbytes

How to prepare:
1. Chat with your AI and have good conversations
2. Mark the best ones as 'good' (feedback = 1) in database
3. Run this script to fine-tune!
    """)
    
    trainer = Phi3Trainer()
    
    # Check if we have data
    conn = sqlite3.connect("my_ai_memory.db")
    c = conn.cursor()
    c.execute("SELECT COUNT(*) FROM chat_memory WHERE feedback >= 1")
    count = c.fetchone()[0]
    conn.close()
    
    if count == 0:
        print("⚠️  No conversations marked for training!")
        print("\n💡 First, mark some good conversations:")
        print("   1. Chat with your AI")
        print("   2. Open my_ai_memory.db")
        print("   3. Set feedback=1 for good conversations")
        print("   4. Run this script again")
    else:
        print(f"✓ Found {count} conversations ready for training")
        response = input("\nStart training? (yes/no): ")
        if response.lower() == 'yes':
            trainer.train()
