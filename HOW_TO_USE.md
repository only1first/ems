# 🚀 How to Use Your AI Assistant

## Quick Start

**Option 1: Double-click START_HERE.bat** (Easiest!)
- Opens server with auto-reload
- Browser opens automatically
- Just leave it running!

**Option 2: Command line**
```bash
cd C:\Users\burag\Desktop\SVB
.venv\Scripts\python app.py
```

## 🔄 Auto-Reload is Already Working!

### What Auto-Reloads Automatically:

✅ **Python Code Changes**
- Edit `personality.py` → SAVE → Server restarts (2 seconds)
- Edit `text_model.py` → SAVE → Server restarts
- Edit `web_researcher.py` → SAVE → Server restarts
- Edit any `.py` file → SAVE → Server restarts

✅ **Stats & Knowledge Base**
- Updates every 5 seconds automatically
- No refresh needed!

✅ **Manual Reload Button**
- Click "🔄 Reload AI" button in browser
- Reloads AI modules without restarting server

### What You DON'T Need to Do:

❌ **DON'T restart the server manually**
❌ **DON'T close and reopen browser**
❌ **DON'T press F5 to refresh**

## 📝 Making Changes

### Example Workflow:

1. **Start server once**: Double-click `START_HERE.bat`
2. **Open browser**: Go to http://localhost:5000
3. **Edit code**: Open `personality.py` in VS Code
4. **Make changes**: Add new responses, etc.
5. **SAVE FILE** (Ctrl+S)
6. **Wait 2 seconds**: Server restarts automatically
7. **Click "🔄 Reload AI"** in browser OR just ask a question
8. **Done!** ✓

### Console Output Shows Reload:

```
 * Detected change in 'personality.py', reloading
 * Restarting with stat
✓ Advanced AI loaded with web search capabilities
 * Debugger is active!
```

## 🎯 Tips

- **Leave server running** while you work
- **Save file** to trigger reload
- **Check console** to see when reload finishes
- **Use Reload AI button** if unsure

## 🐛 If Changes Don't Apply:

1. Check server console - did it detect the change?
2. Click "🔄 Reload AI" button in browser
3. If still not working, restart server (Ctrl+C, then run again)

## 🎨 What Changes DON'T Need Reload:

- HTML/CSS/JavaScript changes in `static/` and `templates/`
- These update on browser refresh (F5)

## 📚 Expanding Vocabulary

Your vocabulary (word patterns for matching) grows automatically:

**Quick expand:**
```bash
python expand_knowledge.py
```

This adds 35 knowledge items across 7 topics, growing vocabulary from ~130 → ~400+!

See [VOCABULARY_GUIDE.md](VOCABULARY_GUIDE.md) for details.
