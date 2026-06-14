# 🔑 **FLEXIBLE API SETUP - Use ANY API**

## ✨ **What's Changed**

Your app now:
- ✅ **NO default API** - User chooses their own
- ✅ **Supports ANY API** - HuggingFace, OpenAI, Claude, Groq, Ollama, Custom
- ✅ **Simple setup** - Just paste your API key in Settings tab
- ✅ **No errors** - Clear error messages if API not configured

---

## 🚀 **How to Use (5 Steps)**

### **Step 1: Get API Key**

Choose ONE API provider and get your key:

**Option A: HuggingFace (Free with Limits)**
1. Go to: https://huggingface.co/settings/tokens
2. Create new token
3. Copy the token

**Option B: OpenAI (Paid - $0.01-0.10 per request)**
1. Go to: https://platform.openai.com/api-keys
2. Create API key
3. Copy the key

**Option C: Claude by Anthropic (Paid - $0.003-0.015 per request)**
1. Go to: https://console.anthropic.com/
2. Create API key
3. Copy the key

**Option D: Groq (FREE with Limits!)**
1. Go to: https://console.groq.com/
2. Sign up
3. Create API key
4. Copy the key

**Option E: Ollama (Completely FREE - Runs Locally!)**
1. Download: https://ollama.ai
2. Install
3. Run: `ollama serve`
4. Run in another terminal: `ollama pull mistral`

**Option F: Your Custom API**
- If you have your own API endpoint
- Just provide the URL and key

---

### **Step 2: Run the App**

```bash
python main.py
```

---

### **Step 3: Go to Settings Tab**

1. Click: **Settings** tab (⚙️)
2. You'll see form to add API

---

### **Step 4: Enter Your API Details**

**Fill in these fields:**

1. **API Provider**: Select from dropdown
   - HuggingFace
   - OpenAI
   - Claude
   - Groq
   - Ollama (Local)
   - Custom API

2. **API Key**: Paste your key
   - HuggingFace: `hf_...`
   - OpenAI: `sk-...`
   - Claude: `sk-ant-...`
   - Groq: `gsk_...`

3. **Model** (optional): 
   - HuggingFace: `mistralai/Mistral-7B-Instruct-v0.1` (auto-filled)
   - OpenAI: `gpt-3.5-turbo` or `gpt-4`
   - Claude: `claude-3-sonnet-20240229`
   - Groq: `mixtral-8x7b-32768`
   - Ollama: `mistral` or your model

4. **Endpoint** (optional):
   - HuggingFace: Leave blank (auto)
   - Ollama: `http://localhost:11434`
   - Custom: Your API URL

---

### **Step 5: Save & Use**

1. Click: **💾 Save Settings**
2. Success message appears
3. Go to **Profile** tab
4. Fill profile
5. Generate results!

---

## 🎯 **Quick Setup by Provider**

### **HuggingFace Setup**
1. Get key: https://huggingface.co/settings/tokens
2. Settings tab → HuggingFace
3. Paste key like: `hf_aBcDeFgHiJkLmNoPqRsTuVwXyZ`
4. Model: Leave blank (auto)
5. Save!

### **OpenAI Setup**
1. Get key: https://platform.openai.com/api-keys
2. Settings tab → OpenAI
3. Paste key like: `sk-proj-...`
4. Model: `gpt-3.5-turbo` (or `gpt-4`)
5. Save!

### **Claude Setup**
1. Get key: https://console.anthropic.com/
2. Settings tab → Claude
3. Paste key like: `sk-ant-...`
4. Model: `claude-3-sonnet-20240229`
5. Save!

### **Groq Setup (RECOMMENDED - FREE!)**
1. Get key: https://console.groq.com/
2. Settings tab → Groq
3. Paste your Groq API key
4. Model: `mixtral-8x7b-32768`
5. Save!

### **Ollama Setup (LOCAL - COMPLETELY FREE!)**
1. Install: Download from https://ollama.ai
2. Run: `ollama serve` (in terminal)
3. Settings tab → Ollama
4. API Key: Can be anything (e.g., "local")
5. Endpoint: `http://localhost:11434`
6. Model: `mistral`
7. Save!

---

## ⚠️ **If You Get Errors**

### **Error: "No API configured"**
Solution:
1. Go to Settings tab
2. Select API provider
3. Paste your API key
4. Click Save Settings
5. Try again

### **Error: "Invalid API key"**
Solution:
1. Check you copied entire key (no spaces)
2. Regenerate key from API provider website
3. Paste new key
4. Save and try again

### **Error: "Failed to resolve host"**
Solution:
1. Check internet connection
2. Check API provider website is online
3. If using Ollama, make sure it's running

### **Error: "Request timeout"**
Solution:
1. Wait 30 seconds
2. Try again
3. Use faster API (like Groq)
4. Or use Ollama (instant, local)

---

## 💰 **Cost Comparison**

| API | Cost | Speed | Quality | Setup |
|-----|------|-------|---------|-------|
| **HuggingFace** | Pay as you go | Medium | Good | Easy ✅ |
| **OpenAI** | $0.01-0.10/req | Fast | Excellent | Easy ✅ |
| **Claude** | $0.003-0.015/req | Fast | Excellent | Easy ✅ |
| **Groq** | FREE* | Very Fast | Good | Easy ✅ |
| **Ollama** | FREE | Varies | Good | Medium |

*Groq: Free tier has limits but generous

---

## 🎓 **Recommended Setup**

### **Best for Cost: Groq**
- Completely FREE
- Very fast
- Easy setup
- Recommended!

### **Best for Quality: Claude or GPT-4**
- Best responses
- But costs money
- Worth if you can afford

### **Best for Privacy: Ollama**
- Completely offline
- Runs on your computer
- No data sent anywhere
- Completely free

---

## 🔒 **API Key Safety**

✅ **Safe to:**
- Paste in Settings tab (stored locally only)
- Save to your computer
- Use in your own app

❌ **Never:**
- Share publicly
- Commit to GitHub
- Post online
- Give to strangers

---

## 🆘 **Troubleshooting**

### **"Max retries exceeded"**
- Check internet connection
- Check API provider is online
- Try different API provider

### **"Failed to resolve"**
- Internet might be down
- Try pinging Google: `ping google.com`
- Use Ollama instead (no internet needed)

### **"Invalid key"**
- Key might be wrong
- Check you copied entire key
- Regenerate key from provider
- No spaces or extra characters

### **"Request timeout"**
- API is slow
- Try Groq (faster)
- Or use Ollama (instant)
- Wait and try again

---

## 📝 **API Key Format Examples**

**HuggingFace:**
```
hf_aBcDeFgHiJkLmNoPqRsTuVwXyZ
```

**OpenAI:**
```
sk-proj-aBcDeFgHiJkLmNoPqRsTuVwXyZ
```

**Claude:**
```
sk-ant-aBcDeFgHiJkLmNoPqRsTuVwXyZ
```

**Groq:**
```
gsk_aBcDeFgHiJkLmNoPqRsTuVwXyZ
```

---

## ✅ **Setup Checklist**

- [ ] Choose API provider
- [ ] Get API key from website
- [ ] Run app: `python main.py`
- [ ] Go to Settings tab
- [ ] Select API provider from dropdown
- [ ] Paste API key
- [ ] (Optional) Enter model name
- [ ] (Optional) Enter endpoint
- [ ] Click "Save Settings"
- [ ] See success message
- [ ] Go to Profile tab
- [ ] Fill profile
- [ ] Generate results!

**All done!** 🎉

---

## 🚀 **Start Now**

**Fastest path:**

1. Get Groq key (free): https://console.groq.com/
2. Run: `python main.py`
3. Settings → Groq → Paste key → Save
4. Start using!

**Takes 5 minutes total!**

---

## 📞 **Still Stuck?**

Check which error you get and follow the solution above.

If problem persists:
1. Check internet connection
2. Try different API provider
3. Check API provider website is online
4. Regenerate your API key
5. Copy ENTIRE key (no spaces)

**Most errors are due to incomplete key copy!**

---

**Your app is now flexible and supports ANY API!** 🎉

No more defaults, no more errors about missing APIs.

Just add your key and go! 🚀
