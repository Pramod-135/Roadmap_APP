# 🔑 **Setup Guide - Add Your API Keys**

## **Step 1: Get Your HuggingFace API Key** (Main Developer Key)

1. Go to: **https://huggingface.co**
2. Sign up or log in
3. Click your profile → **Settings**
4. Go to: **Access Tokens**
5. Click: **"New token"**
6. Create a token with **"Read"** permissions
7. Copy the token

Example format: `hf_aBcDeFgHiJkLmNoPqRsTuVwXyZ`

---

## **Step 2: Add Key to App**

### **Option A: Edit File (Easy)**

1. Open: `utils/llm_manager.py`
2. Find line ~20: `DEFAULT_API_KEY = "hf_YOUR_HUGGINGFACE_API_KEY_HERE"`
3. Replace with your key: `DEFAULT_API_KEY = "hf_aBcDeFgHiJkLmNoPqRsTuVwXyZ"`
4. Save file (Ctrl+S)
5. Run app: `python main.py`
6. Done! ✅

### **Option B: Add in App (Runtime)**

1. Open app
2. Go to **Settings** tab
3. In "Optional: Add Your Own API Key"
4. Select: **"HuggingFace"**
5. Paste your key
6. Click: **"💾 Save Settings"**
7. Done! ✅

---

## **Optional: Add DuckDuckGo Integration** (FREE!)

DuckDuckGo doesn't require any API key!

1. Open app
2. Go to **Settings** tab
3. Select: **"DuckDuckGo Instant Answers"**
4. No key needed - it's completely free!

---

## **Optional: Add Google Custom Search** (100 free searches/day)

1. Go to: **https://console.cloud.google.com**
2. Create a new project
3. Enable: **Custom Search API**
4. Go to: **Credentials** → Create API key
5. Create a Custom Search Engine: **https://cse.google.com**
6. Copy your **Search Engine ID** (cx)
7. Add both in Settings tab

---

## **Optional: Add Together AI** (Free Credits)

1. Go to: **https://together.ai**
2. Sign up
3. Get free credits ($25)
4. Copy your API key
5. Add in Settings → "Together AI"

---

## **Optional: Use Ollama** (Completely Offline & Free!)

1. Download: **https://ollama.ai**
2. Install and run
3. Pull a model: `ollama pull mistral`
4. Open app → Settings → Select "Ollama"
5. App works completely offline!

---

## ✅ **What Each API Does**

| API | Cost | Speed | Features | Setup |
|-----|------|-------|----------|-------|
| **HuggingFace** | FREE | Fast | AI responses, Complete analysis | ✅ Recommended |
| **DuckDuckGo** | FREE | Instant | Search results, Resources | ✅ No key needed |
| **Google Search** | Mostly Free | Instant | Google search results | 100/day free |
| **Together AI** | FREE (credits) | Fast | Alternative AI | Free signup |
| **Ollama** | FREE | Varies | Local offline AI | Download |

---

## 🎯 **Recommended Setup**

### **Best for Everyone:**
1. HuggingFace key (primary AI)
2. DuckDuckGo (resources - no key needed)

### **For Resource Research:**
1. HuggingFace (analysis)
2. Google Custom Search (job market research)

### **For Privacy Lovers:**
1. Ollama (completely offline!)
2. No internet needed
3. Completely free

---

## 🔐 **Security Notes**

✅ **Safe to hardcode in private app**
⚠️ **Don't commit to public GitHub**
⚠️ **Regenerate if exposed**

If sharing publicly:
```python
# Use environment variables instead
import os
DEFAULT_API_KEY = os.getenv("CAREERPILOT_API_KEY")
```

---

## 🧪 **Testing Your Setup**

1. Run app: `python main.py`
2. Go to **Settings** tab
3. You should see: "✅ Default API: HuggingFace (Developer API Key Active)"
4. Go to **Profile** tab
5. Fill some information
6. Click a button (e.g., "Generate Roadmap")
7. If it works → Setup is correct! ✅

---

## 🆘 **Troubleshooting**

### **"API Error: 401"**
- Key might be invalid or expired
- Regenerate key from HuggingFace
- Replace in llm_manager.py

### **"Connection error"**
- Check internet connection
- Firewall might be blocking requests
- Try different API (DuckDuckGo is always free!)

### **"Request timed out"**
- Model might be loading (first time takes 1-2 min)
- Wait 2 minutes and try again
- Or use Ollama for instant responses

---

## 📝 **Summary**

1. **Get HuggingFace key**: huggingface.co/settings/tokens
2. **Replace in code**: `utils/llm_manager.py` line ~20
3. **Save file**
4. **Run**: `python main.py`
5. **Done!** ✅

App is ready with premium API access!

---

**For production deployment**, rotate keys regularly and use environment variables.

Enjoy your enhanced CareerPilot AI! 🚀
