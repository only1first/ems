# 🚀 Launch Guide - AI Assistant Project

## Quick Start (Recommended)

### First Time Setup
1. **Double-click** `START_HERE.bat`
2. Wait for the server to start
3. Open your browser to: **http://localhost:5000**
4. Start chatting with your AI!

That's it! The system will auto-reload when you make code changes.

---

## 📋 Detailed Launch Instructions

### Method 1: Using START_HERE.bat (Easiest)
```bash
# Just double-click START_HERE.bat
# Or from command line:
START_HERE.bat
```

**Features:**
- ✅ Auto-reload enabled (code changes restart server automatically)
- ✅ Beautiful console interface
- ✅ No manual restart needed
- ✅ Press Ctrl+C to stop

### Method 2: Manual Python Launch
```bash
# Activate virtual environment
.venv\Scripts\activate

# Run the Flask app
python app.py

# Open browser to http://localhost:5000
```

### Method 3: Alternative Batch Files
```bash
# Setup and run (first time)
run_setup.bat

# Just run (after setup)
run.bat

# Development mode
run_dev.bat
```

---

## 🔧 Setup Instructions

### Prerequisites
- Python 3.8 or higher
- Windows OS (for .bat files)
- Internet connection (for web search features)

### Initial Setup

1. **Install Python Dependencies**
   ```bash
   # Create virtual environment (if not exists)
   python -m venv .venv
   
   # Activate virtual environment
   .venv\Scripts\activate
   
   # Install requirements
   pip install -r requirements.txt
   ```

2. **Configure Brave Search API (Optional but Recommended)**
   
   a. Get your FREE API key:
      - Visit: https://brave.com/search/api/
      - Sign up for free tier (2,000 queries/month)
      - Copy your API key
   
   b. Create `.env` file:
      ```bash
      # Copy the example file
      copy .env.example .env
      
      # Edit .env and add your API key
      notepad .env
      ```
   
   c. Add your API key to `.env`:
      ```
      BRAVE_API_KEY=your_actual_api_key_here
      ```

3. **Launch the Application**
   ```bash
   START_HERE.bat
   ```

---

## 🌐 Accessing the Web Interface

Once the server is running, open your browser to:
- **Local:** http://localhost:5000
- **Network:** http://YOUR_IP:5000 (accessible from other devices on your network)

### Web Interface Features
- 💬 Chat with AI
- 🔍 Web search with source citations
- 📚 Teach the AI new knowledge
- 📊 View statistics
- 🔄 Reload AI system without restart
- 👍👎 Provide feedback on responses

---

## 🔍 Search Engine Configuration

The system uses multiple search engines with automatic fallback:

### Priority Order (with Brave API configured):
1. **Brave Search API** (Official, most reliable)
2. **DuckDuckGo** (Privacy-focused, no tracking)
3. **Brave Search Scraping** (Fallback)
4. **CoinDesk** (For crypto-specific queries)

### Without Brave API:
1. **DuckDuckGo** (Primary)
2. **Brave Search Scraping** (Fallback)
3. **CoinDesk** (For crypto queries)

### Why Use Brave Search API?
- ✅ **More reliable** - Official API vs web scraping
- ✅ **Better results** - Access to full search index
- ✅ **Faster** - Direct API calls
- ✅ **More secure** - No scraping detection issues
- ✅ **Free tier** - 2,000 queries/month at no cost
- ✅ **Privacy-focused** - No tracking, independent index

---

## 🛠️ Troubleshooting

### Server Won't Start
```bash
# Check if port 5000 is already in use
netstat -ano | findstr :5000

# Kill the process if needed
taskkill /PID <process_id> /F

# Or use a different port
set FLASK_RUN_PORT=5001
python app.py
```

### Missing Dependencies
```bash
# Reinstall all requirements
pip install -r requirements.txt --force-reinstall
```

### Brave Search API Not Working
```bash
# Check if API key is set
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key:', os.getenv('BRAVE_API_KEY'))"

# Verify .env file exists
dir .env

# Test API connection
python -c "from brave import Brave; import os; from dotenv import load_dotenv; load_dotenv(); b = Brave(os.getenv('BRAVE_API_KEY')); print(b.search('test'))"
```

### Virtual Environment Issues
```bash
# Recreate virtual environment
rmdir /s /q .venv
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

---

## 📝 Development Mode

### Auto-Reload Feature
The Flask app runs with `debug=True` and `use_reloader=True`, which means:
- ✅ Code changes automatically restart the server
- ✅ No need to manually restart
- ✅ Just save your file and refresh the browser

### Making Code Changes
1. Edit any `.py` file
2. Save the file
3. Server automatically restarts
4. Click "Reload AI" button in web interface (if needed)
5. Continue testing

### Hot Reload Command
You can also manually reload the AI system without restarting:
- Type `reload` in the chat
- Or click the "Reload AI" button in the web interface

---

## 🔒 Security Notes

### API Keys
- ⚠️ Never commit `.env` file to Git
- ⚠️ Keep your API keys private
- ✅ Use `.env.example` as a template
- ✅ Add `.env` to `.gitignore`

### Network Access
- The server binds to `0.0.0.0` (all interfaces)
- Accessible from other devices on your network
- Use firewall rules if needed for security

---

## 📊 System Requirements

### Minimum Requirements
- **OS:** Windows 10/11
- **Python:** 3.8+
- **RAM:** 4GB
- **Storage:** 2GB free space
- **Internet:** Required for web search

### Recommended Requirements
- **OS:** Windows 11
- **Python:** 3.10+
- **RAM:** 8GB+
- **Storage:** 5GB free space
- **Internet:** Broadband connection

---

## 🎯 Next Steps

After launching successfully:

1. **Test the AI**
   - Ask questions
   - Try web search queries
   - Teach it new knowledge

2. **Configure Brave Search API**
   - Get better search results
   - More reliable than scraping

3. **Explore Features**
   - Check out `ADVANCED_FEATURES.md`
   - Try the feedback system
   - View conversation history

4. **Customize**
   - Edit `personality.py` for different AI personality
   - Modify `templates/index.html` for UI changes
   - Add custom knowledge in `knowledge_base.json`

---

## 📚 Additional Resources

- **Setup Guide:** `SETUP_GUIDE.md`
- **Advanced Features:** `ADVANCED_FEATURES.md`
- **Vocabulary Guide:** `VOCABULARY_GUIDE.md`
- **How to Use:** `HOW_TO_USE.md`

---

## 🆘 Getting Help

If you encounter issues:

1. Check this guide's troubleshooting section
2. Review error messages in the console
3. Check if all dependencies are installed
4. Verify Python version compatibility
5. Ensure virtual environment is activated

---

## 🎉 Success Indicators

You'll know everything is working when you see:

```
🌐 Starting AI Web Server...
📱 Open http://localhost:5000 in your browser
🔄 Auto-reload enabled - changes will update automatically!
✓ Brave Search API initialized (if configured)
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://YOUR_IP:5000
```

Happy chatting! 🤖✨
