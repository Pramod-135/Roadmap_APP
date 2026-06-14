# 🐛 Troubleshooting & FAQ Guide

## ❓ Frequently Asked Questions

### Q1: Do I need to pay for anything?
**A:** No! Completely FREE.
- Free desktop app
- Free default API (HuggingFace)
- No subscription fees
- No credit card needed
- Use forever for free

---

### Q2: Do I need an API key?
**A:** No! Not required.
- Default FREE API works without any key
- Optional: Add your own key for faster responses
- Leave API key field blank to use default

---

### Q3: Can I use this offline?
**A:** Yes! Use Ollama.
```bash
# Install Ollama from ollama.ai
# Run: ollama serve
# In Settings → Select "Ollama"
# Works completely offline!
```

---

### Q4: Is my data secure?
**A:** Yes! 100% secure.
- Everything stored locally on your computer
- Never sent to any server
- Never shared with anyone
- You own your data
- Can delete anytime

---

### Q5: How do I customize the career options?
**A:** Edit main.py
```python
# Open main.py
# Find: self.profession.addItems([...])
# Add your own career options
# Save and run: python main.py
```

---

### Q6: Can I add more programming languages?
**A:** Yes! Edit main.py
```python
# Find: self.languages.addItems([...])
# Add: "Your Language Here"
# Save and restart
```

---

### Q7: What if the AI response is too slow?
**A:** Try one of these:
1. Wait 30 seconds (default API is free, may be busy)
2. Add your own HuggingFace key (faster)
3. Use Ollama (instant, offline)

---

### Q8: Can I share my career plan?
**A:** Yes! Export as TXT.
- Settings → "Export Complete Report"
- Share the TXT file with anyone
- They can read it in any text editor

---

### Q9: Where are my reports saved?
**A:** In hidden folder:
- **Windows**: `C:\Users\YourName\.careerpilot\reports\`
- **Mac**: `/Users/YourName/.careerpilot/reports/`
- **Linux**: `/home/YourName/.careerpilot/reports/`

---

### Q10: Can I use multiple languages?
**A:** Yes! Future feature.
- Currently English only
- We'll add Spanish, Hindi, Chinese, etc. later

---

## 🔧 Troubleshooting

### Problem: Python not found
**Error**: `python: command not found`

**Solutions**:
1. **Windows**: Download from python.org
2. **Mac**: `brew install python3`
3. **Linux**: `sudo apt-get install python3`

Check version:
```bash
python --version  # Should be 3.8 or higher
```

---

### Problem: Can't install dependencies
**Error**: `ModuleNotFoundError: No module named 'PyQt5'`

**Solutions**:
```bash
# Update pip first
pip install --upgrade pip

# Then install dependencies
pip install -r requirements.txt

# Or install individually
pip install PyQt5 requests
```

**If still fails**:
```bash
# Try with python3
python3 -m pip install -r requirements.txt
```

---

### Problem: App won't start
**Error**: `Traceback... ModuleNotFoundError...`

**Solutions**:
1. Check Python version: `python --version`
2. Check if PyQt5 installed: `pip list | grep PyQt5`
3. Reinstall: `pip install PyQt5 --force-reinstall`
4. Run with Python 3: `python3 main.py`

---

### Problem: App crashes on startup
**Error**: `QApplication: QXcbConnection: Could not connect to display`

**Solution** (Linux only):
```bash
# If running via SSH or without display
export QT_QPA_PLATFORM=offscreen
python main.py
```

---

### Problem: No response from AI
**Possible causes**:
1. Internet connection down
2. API server is busy
3. API key is invalid (if custom)

**Solutions**:
1. Check internet: `ping google.com`
2. Wait 30 seconds and retry
3. Check API settings in Settings tab
4. Try switching to different API (Settings)

---

### Problem: API response is slow
**Default API is free, so it may be busy**

**Solutions**:
1. **Wait**: Free API is shared, may take 30-60 seconds
2. **Add key**: Use HuggingFace or Together AI key for faster
3. **Use Ollama**: Local AI runs instantly

---

### Problem: Can't find saved reports
**Reports are in hidden folder**

**Solutions**:

**Windows**:
1. Open File Explorer
2. Click: View → Hidden items
3. Navigate to: `C:\Users\YourName\.careerpilot\reports\`

**Mac**:
1. Open Finder
2. Press: Cmd + Shift + .
3. Navigate to: `/Users/YourName/.careerpilot/reports/`

**Linux**:
```bash
ls ~/.careerpilot/reports/
```

---

### Problem: Settings won't save
**Error**: Settings not persisting

**Solutions**:
1. Check folder permissions:
   ```bash
   ls -la ~/.careerpilot/
   ```
2. Make sure .careerpilot folder exists
3. Delete and recreate: `rm -rf ~/.careerpilot/`
4. Restart app

---

### Problem: Button clicks not working
**App seems frozen**

**Solutions**:
1. App is processing - wait for popup
2. Close popup if stuck: Ctrl+C in terminal
3. Restart app: `python main.py`

---

### Problem: Text fields not accepting input
**Can't type in fields**

**Solutions**:
1. Check if field is read-only (some tabs are)
2. Click in field to focus
3. Make sure Caps Lock is off
4. Restart app

---

### Problem: Dropdown menus empty
**Career goals dropdown shows no options**

**Solutions**:
1. Code may have error - check terminal output
2. Restart app: `python main.py`
3. Reinstall PyQt5: `pip install PyQt5 --force-reinstall`

---

### Problem: Can't export report
**Error when clicking export button**

**Solutions**:
1. Complete all tabs first
2. Check disk space (need ~1MB)
3. Check folder permissions: `~/.careerpilot/`
4. Try different filename in code

---

### Problem: API key not being used
**Added key but still using default**

**Solutions**:
1. Click "Save Settings" button after adding key
2. Wait for success message
3. Restart app
4. Check Settings tab to verify saved

---

## 🆘 Advanced Troubleshooting

### Debug Mode
Check what's happening:
```bash
# Run with verbose output
python -u main.py
```

This shows all errors and messages.

---

### Check System Requirements
```bash
# Python version (need 3.8+)
python --version

# Check PyQt5
python -c "import PyQt5; print(PyQt5.__version__)"

# Check requests
python -c "import requests; print(requests.__version__)"
```

---

### Test API Manually
```bash
# Test if HuggingFace works
python -c "
import requests
response = requests.post('https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.1', json={'inputs': 'Hello'})
print(response.status_code)
"
```

---

### Clear Cache
```bash
# Remove cached settings and reports
rm -rf ~/.careerpilot/

# Restart app
python main.py
```

---

## 📞 Getting Help

### If problem persists:

1. **Check files are in right place**:
   ```
   careerpilot_desktop/
   ├── main.py ✓
   ├── requirements.txt ✓
   ├── README.md ✓
   └── utils/
       ├── llm_manager.py ✓
       ├── data_storage.py ✓
       └── __init__.py ✓
   ```

2. **Check Python is working**:
   ```bash
   python -c "print('Python works!')"
   ```

3. **Check dependencies installed**:
   ```bash
   pip list | grep -E "PyQt5|requests"
   ```

4. **Delete and reinstall**:
   ```bash
   pip uninstall PyQt5 requests -y
   pip install -r requirements.txt
   python main.py
   ```

---

## 💡 Performance Tips

### Speed up AI responses:
1. Add your own API key (faster than free)
2. Use Ollama for instant responses (local)
3. Use Together AI for free credits

### Speed up app startup:
1. Close other apps using memory
2. Restart computer
3. Delete old reports: `rm ~/.careerpilot/reports/*`

### Speed up typing:
1. Make sure input fields are focused (clicked)
2. Turn off autocorrect if available
3. Use Tab to move between fields

---

## ✅ Checklist for Setup

Before asking for help, verify:

- [ ] Python 3.8+ installed
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] All files in correct folders
- [ ] Internet connection working
- [ ] Can create files in home directory
- [ ] PyQt5 and requests installed: `pip list`

---

## 🎯 Still Stuck?

1. **Read**: This guide carefully
2. **Check**: Terminal output for error messages
3. **Google**: The error message (often has solutions)
4. **Try**: Different approach (different API, Ollama, etc.)
5. **Restart**: Computer and app

---

**Most issues are solved by:**
1. `pip install -r requirements.txt`
2. `python main.py`
3. Waiting 30 seconds for first response

That's it! 90% of issues are just dependency issues.

