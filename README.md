# 🤖 AI Assistant - Privacy-Focused Conversational AI

A powerful, privacy-focused AI assistant with web search capabilities, conversational memory, and a beautiful web interface. Built with Flask, featuring multiple search engines including Brave Search API and DuckDuckGo.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/flask-2.3.3-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## ✨ Features

### 🔍 **Multi-Engine Web Search**
- **Brave Search API** - Official API integration (recommended)
- **DuckDuckGo** - Privacy-focused search with no tracking
- **Automatic Fallback** - Seamlessly switches between engines
- **Source Citations** - Always shows where information comes from

### 💬 **Conversational AI**
- Natural, human-like responses
- Context-aware conversations
- Personality customization
- Memory of past interactions

### 📚 **Learning System**
- Teach the AI new knowledge
- Persistent knowledge base
- Auto-learning from web sources
- SQLite-based conversation memory

### 🎨 **Beautiful Web Interface**
- Modern, responsive design
- Real-time chat interface
- Source citations display
- Feedback system (👍/👎)
- Statistics dashboard

### 🔒 **Privacy-Focused**
- No data tracking
- Local processing
- Privacy-first search engines
- Secure API handling

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ai-assistant.git
cd ai-assistant
```

### 2. Install Dependencies
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 3. Configure Brave Search API (Optional but Recommended)
```bash
# Copy environment template
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac

# Edit .env and add your API key
# Get free API key from: https://brave.com/search/api/
```

### 4. Launch the Application
```bash
# Windows:
START_HERE.bat

# Or manually:
python app.py
```

### 5. Open in Browser
Navigate to: **http://localhost:5000**

## 📋 Requirements

- **Python:** 3.8 or higher
- **OS:** Windows, Linux, or macOS
- **RAM:** 4GB minimum (8GB recommended)
- **Internet:** Required for web search features

## 🔧 Configuration

### Brave Search API Setup

1. **Get API Key** (Free Tier: 2,000 queries/month)
   - Visit: https://brave.com/search/api/
   - Sign up and get your API key

2. **Configure Environment**
   ```bash
   # Create .env file
   BRAVE_API_KEY=your_api_key_here
   PREFERRED_SEARCH_ENGINE=auto
   ```

3. **Verify Setup**
   ```bash
   python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key configured:', bool(os.getenv('BRAVE_API_KEY')))"
   ```

## 📖 Documentation

- **[Launch Guide](LAUNCH_GUIDE.md)** - Detailed launch instructions
- **[Setup Guide](SETUP_GUIDE.md)** - Complete setup walkthrough
- **[Advanced Features](ADVANCED_FEATURES.md)** - Advanced capabilities
- **[How to Use](HOW_TO_USE.md)** - User guide

## 🎯 Usage Examples

### Basic Chat
```
You: What's the latest news about AI?
AI: Here are the latest updates I found:
    1. [Recent AI breakthrough...]
    2. [New AI regulations...]
    Sources: [1] TechCrunch, [2] The Verge
```

### Teaching the AI
```
You: teach What is Python? | Python is a programming language
AI: ✓ Learned! Now I know 42 things.
```

### Web Research
```
You: What are the benefits of meditation?
AI: Based on my research:
    1. Reduces stress and anxiety...
    2. Improves focus and concentration...
    Sources: [1] Healthline, [2] Mayo Clinic
```

## 🏗️ Project Structure

```
ai-assistant/
├── app.py                  # Flask web server
├── main_system.py          # Core AI system
├── text_model.py           # Learning & knowledge base
├── web_researcher.py       # Multi-engine web search
├── personality.py          # Conversational AI
├── chat_memory.py          # SQLite conversation memory
├── answer_formatter.py     # Response formatting
├── image_generator.py      # Simple image generation
├── requirements.txt        # Python dependencies
├── .env.example           # Environment template
├── .gitignore             # Git ignore rules
├── START_HERE.bat         # Quick launch script
├── templates/
│   └── index.html         # Web interface
└── static/
    ├── css/
    │   └── style.css      # Styles
    └── js/
        └── app.js         # Frontend logic
```

## 🔍 Search Engine Details

### Brave Search API (Recommended)
- ✅ Official API integration
- ✅ Most reliable results
- ✅ 2,000 free queries/month
- ✅ Privacy-focused
- ✅ Independent search index

### DuckDuckGo
- ✅ No tracking
- ✅ Privacy-first
- ✅ No API key required
- ⚠️ Rate limits may apply

### Automatic Fallback
The system automatically tries engines in order:
1. Brave Search API (if configured)
2. DuckDuckGo
3. Brave Search Scraping (fallback)
4. CoinDesk (for crypto queries)

## 🛠️ Development

### Auto-Reload Feature
The Flask app runs with auto-reload enabled:
```bash
# Make changes to any .py file
# Save the file
# Server automatically restarts
# Click "Reload AI" in browser
```

### Manual Reload
```bash
# In chat interface, type:
reload

# Or click the "Reload AI" button
```

### Running Tests
```bash
# Test web search
python web_researcher.py

# Test AI system
python main_system.py

# Test text model
python text_model.py
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Brave Search** - Privacy-focused search API
- **DuckDuckGo** - Privacy-first search engine
- **Flask** - Web framework
- **scikit-learn** - Machine learning library

## 📧 Contact

For questions or support, please open an issue on GitHub.

## 🔮 Future Enhancements

- [ ] Voice input/output
- [ ] Multi-language support
- [ ] Advanced LLM integration (Phi-3, Mistral)
- [ ] Fine-tuning capabilities
- [ ] Mobile app
- [ ] Browser extension
- [ ] API endpoints for external integration

## ⚠️ Disclaimer

This AI assistant is for educational and personal use. Always verify important information from authoritative sources.

---

Made with ❤️ by the AI Assistant Team

**Star ⭐ this repo if you find it useful!**
