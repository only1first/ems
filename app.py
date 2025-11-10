from flask import Flask, render_template, request, jsonify
import sys
import os

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Import AI system
from main_system import MyAISystem
from chat_memory import ChatMemory

app = Flask(__name__)
ai_system = None
chat_memory = ChatMemory()  # SQLite memory

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/reload', methods=['POST'])
def reload_system():
    """Manually reload the AI system"""
    global ai_system
    try:
        # Reload modules
        from importlib import reload as reload_module
        import main_system
        import personality
        import text_model
        
        reload_module(text_model)
        reload_module(personality)
        reload_module(main_system)
        
        # Reinitialize
        ai_system = main_system.MyAISystem()
        
        return jsonify({
            'success': True,
            'message': '✓ System reloaded successfully!'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Reload failed: {str(e)}'
        })

@app.route('/api/chat', methods=['POST'])
def chat():
    global ai_system
    
    if ai_system is None:
        print("Initializing AI system...")
        ai_system = MyAISystem()
    
    data = request.json
    user_message = data.get('message', '').strip()
    
    if not user_message:
        return jsonify({
            'response': 'Please type a message!',
            'image': None,
            'sources': []
        })
    
    print(f"Received: {user_message}")
    
    # Handle special commands
    if user_message.lower() == 'reload':
        # Reload the AI system
        from importlib import reload as reload_module
        import main_system
        reload_module(main_system)
        ai_system = main_system.MyAISystem()
        return jsonify({
            'response': '✓ System reloaded successfully!',
            'image': None,
            'sources': []
        })
    
    # Process the message through conversational AI
    try:
        result = ai_system.process_request(user_message)
        response_text = result.get('response', 'Sorry, something went wrong.')
        image_data = result.get('image', None)
        
        print(f"Response: {response_text[:100]}...")
        
        # Get sources if available
        sources = []
        if hasattr(ai_system, 'conversational_ai') and ai_system.conversational_ai:
            sources = ai_system.conversational_ai.last_sources
            print(f"Sources: {len(sources)}")
        
        # Save to memory database and get conversation ID
        conv_id = chat_memory.save_conversation(user_message, response_text, sources)
        
        return jsonify({
            'response': response_text,
            'image': image_data,
            'sources': sources,
            'conversation_id': conv_id  # For feedback
        })
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({
            'response': f'Sorry, an error occurred: {str(e)}',
            'image': None,
            'sources': []
        })

@app.route('/api/teach', methods=['POST'])
def teach():
    global ai_system
    data = request.json
    question = data.get('question', '')
    answer = data.get('answer', '')
    
    if ai_system and question and answer:
        ai_system.text_ai.add_knowledge(question, answer)
        return jsonify({'success': True, 'message': f'Learned! Now I know {ai_system.text_ai.get_stats()["total_knowledge"]} things.'})
    
    return jsonify({'success': False, 'message': 'Invalid input'})

@app.route('/api/feedback', methods=['POST'])
def submit_feedback():
    """Submit feedback for a conversation"""
    data = request.json
    conv_id = data.get('conversation_id')
    feedback = data.get('feedback')  # 1 for good, -1 for bad
    
    if conv_id and feedback in [1, -1]:
        chat_memory.mark_feedback(conv_id, feedback)
        feedback_text = "👍 Good" if feedback == 1 else "👎 Bad"
        return jsonify({
            'success': True,
            'message': f'Feedback saved: {feedback_text}'
        })
    
    return jsonify({'success': False, 'message': 'Invalid feedback'})

@app.route('/api/stats', methods=['GET'])
def stats():
    global ai_system
    base_stats = {'total_knowledge': 0, 'trained': False}
    
    if ai_system:
        base_stats = ai_system.text_ai.get_stats()
    
    # Add memory stats
    memory_stats = chat_memory.get_stats()
    base_stats.update(memory_stats)
    
    return jsonify(base_stats)

if __name__ == '__main__':
    print("🌐 Starting AI Web Server...")
    print("📱 Open http://localhost:5000 in your browser")
    print("🔄 Auto-reload enabled - changes will update automatically!")
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=True)
