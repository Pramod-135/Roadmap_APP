# 🚀 CareerPilot AI - Desktop Application

> Your Personal AI Career Coach - Completely Free, No API Keys Required!

## ✨ Features

### ✅ Completely FREE (No Credit Card Needed!)
- **Default API**: HuggingFace Inference API (FREE, no authentication required)
- **NO monthly costs** - Use forever free
- **Optional**: Add your own API key if you want (HuggingFace, Together AI, Ollama)

### ✅ Professional Desktop App (Not a Web App)
- Native PyQt5 GUI
- Smooth tab-based navigation
- Beautiful, modern UI
- Responsive and fast
- Works offline (with Ollama)

### ✅ Comprehensive Career Planning
1. **Profile Assessment** 📋
   - Current job/role
   - Years of experience
   - Career goals (profession dropdown)
   - Programming languages
   - Topics of interest (checkboxes)
   - Available study time

2. **Learning Roadmap** 🗺️
   - 3-6 month personalized plan
   - Learning phases
   - Skill progression
   - Time allocation

3. **Project Recommendations** 🎯
   - 5-7 portfolio projects
   - Difficulty levels
   - Tech stack suggestions
   - Duration estimates

4. **Learning Resources** 📚
   - Free courses and tutorials
   - Premium options
   - Community platforms
   - Open-source projects

5. **AI Mentorship** 🧑‍🏫
   - Career guidance
   - Technical tips
   - Interview preparation
   - Job search strategy

6. **Settings & Export** ⚙️
   - Optional custom API setup
   - Export complete report
   - Save data locally

---

## 🎯 What Makes This Special

### ✅ Default FREE API
- **No signup required**
- **No authentication needed**
- **No API key required**
- **Just works out of the box**

### ✅ User Can Override
If users want faster/better responses:
- Add HuggingFace API key (free tier)
- Add Together AI key (free credits)
- Use local Ollama (runs on their machine)
- Use any custom API

### ✅ Professional UI with Smooth Transitions
- Tab-based navigation
- Professional styling
- Modern, clean design
- Responsive layout
- Color-coded buttons

### ✅ Dropdown Menus & Checkboxes
**Career Goals (Dropdown):**
- Software Engineer
- Data Scientist
- DevOps Engineer
- Full-Stack Developer
- Frontend Developer
- Backend Developer
- AI/ML Engineer
- Cloud Architect
- Product Manager
- And 6+ more options

**Programming Languages (Dropdown):**
- Python
- JavaScript
- Java
- C++
- C#
- Go
- Rust
- TypeScript
- And 7+ more options

**Topics of Interest (Checkboxes):**
- Web Development
- Mobile Development
- AI/Machine Learning
- DevOps/Cloud
- Data Science
- Cybersecurity
- Game Development
- Desktop Applications
- Blockchain
- IoT

---

## 📦 Installation

### Step 1: Install Python (3.8+)
Download from https://www.python.org/downloads/

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

Only 2 dependencies:
- **PyQt5** - For the GUI
- **requests** - For API calls

### Step 3: Run the App
```bash
python main.py
```

**That's it!** The app opens immediately.

---

## 🚀 How to Use

### First Time Setup
1. **Open the app**: `python main.py`
2. **Go to Settings tab**: Check API status (should show "Ready to Use")
3. **You're ready!** Default FREE API is active

### Create Your Career Plan
1. **Profile Tab** 📋
   - Fill in your current job
   - Select your career goal from dropdown
   - Select programming language (if relevant)
   - Check topics you're interested in
   - Set available study time
   - Enter current skills
   - Click "Analyze My Profile"

2. **Roadmap Tab** 🗺️
   - Click "Generate My Roadmap"
   - AI creates your 3-6 month learning plan

3. **Projects Tab** 🎯
   - Click "Find My Projects"
   - Get portfolio project recommendations

4. **Resources Tab** 📚
   - Click "Find Resources"
   - Get free and paid learning resources

5. **Mentorship Tab** 🧑‍🏫
   - Click "Get Mentorship"
   - Get career guidance from AI mentor

6. **Settings Tab** ⚙️
   - (Optional) Add your own API key
   - Export your complete career plan as TXT
   - Check API status

---

## 🔑 API Configuration

### Default (Recommended)
✅ **HuggingFace API (FREE)**
- No signup needed
- No API key needed
- Works out of the box
- Generates complete responses in 20-30 seconds

### Optional: Add Your Own API

#### Option 1: HuggingFace with Key
```
Go to: https://huggingface.co
1. Sign up (free)
2. Create API key
3. Settings → Add API key
```

#### Option 2: Together AI (Free Credits)
```
Go to: https://together.ai
1. Sign up
2. Get free credits ($25)
3. Create API key
4. Settings → Select "Together AI" → Add key
```

#### Option 3: Ollama (Local - Completely Offline)
```
1. Download: https://ollama.ai
2. Install and run: ollama pull mistral
3. Settings → Select "Ollama" 
4. App runs completely offline!
```

#### Option 4: Custom API
```
1. Use any LLM API
2. Settings → Select "Custom API"
3. Add your API key
```

---

## 💾 Where Your Data is Stored

Everything saved locally on your computer:
```
~/.careerpilot/
├── settings.json        (Your settings)
└── reports/
    ├── Career_Plan_20240612_123456.txt
    ├── Career_Plan_20240613_145632.txt
    └── ...
```

**Your data is always yours.** Never sent anywhere.

---

## 📊 What You Can Customize

### Career Goals Dropdown
Edit in `main.py` - `create_profile_tab()`:
```python
self.profession.addItems([
    "Software Engineer",
    "Data Scientist",
    # Add your own options here
])
```

### Programming Languages
Edit in `main.py` - `create_profile_tab()`:
```python
self.languages.addItems([
    "Python",
    "JavaScript",
    # Add your own languages
])
```

### Topics of Interest
Edit in `main.py` - `create_profile_tab()`:
```python
topics = [
    ("Web Development", "web"),
    ("Mobile Development", "mobile"),
    # Add your own topics
]
```

---

## 🎨 Customization Ideas

### Suggestions to Add:

1. **Education Level Dropdown**
   ```python
   self.education = QComboBox()
   self.education.addItems([
       "High School",
       "Associate's",
       "Bachelor's",
       "Master's",
       "Self-taught",
       "Bootcamp"
   ])
   ```

2. **Location for Job Market Info**
   ```python
   self.location = QComboBox()
   self.location.addItems([
       "United States",
       "Europe",
       "Asia",
       "India",
       "Remote"
   ])
   ```

3. **Budget for Learning**
   ```python
   self.budget = QSpinBox()
   self.budget.setRange(0, 10000)
   self.budget.setValue(500)
   ```

4. **Commitment Level**
   ```python
   self.commitment = QComboBox()
   self.commitment.addItems([
       "Casual (Hobby)",
       "Part-time",
       "Full-time",
       "Intensive"
   ])
   ```

5. **Track Progress** (Tab)
   - Show weekly progress
   - Track completed projects
   - Show milestones achieved

6. **Community Tab**
   - Share plans
   - Join study groups
   - Find accountability partners

---

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'PyQt5'"
```bash
pip install PyQt5
```

### "Connection error" or API timeout
- Check your internet connection
- Try clicking the button again
- If it persists, check your API settings

### App is slow
- Default API may be busy
- Add your own HuggingFace key for faster responses
- Or use Ollama for instant local responses

### Can't find reports
- They're saved in: `~/.careerpilot/reports/`
- On Windows: `C:\Users\YourName\.careerpilot\reports\`
- On Mac: `/Users/YourName/.careerpilot/reports/`

---

## 📚 Code Structure

```
careerpilot_desktop/
├── main.py                    ← Main app (run this!)
├── requirements.txt           ← Dependencies
├── README.md                  ← This file
│
└── utils/
    ├── llm_manager.py         ← AI model handler
    ├── data_storage.py        ← Save/export data
    └── __init__.py
```

### Key Components

**main.py** - CareerPilotApp class
- Handles all UI
- Creates 6 tabs
- Manages user input
- Displays results
- Handles threading

**llm_manager.py** - LLMManager class
- Connects to FREE API by default
- Falls back gracefully
- Supports custom APIs
- No hardcoded keys

**data_storage.py** - DataStorage class
- Saves settings locally
- Generates reports
- Exports data
- Manages file storage

---

## 🚀 Advanced Usage

### Using with Ollama (Offline)
```bash
# Install Ollama
# Download from: https://ollama.ai

# Run Ollama
ollama serve

# In another terminal, download a model
ollama pull mistral

# Open CareerPilot
# Go to Settings → Select "Ollama"
# App now works completely offline!
```

### Using Custom API
```python
# In settings tab
api_provider = "Custom API"
api_key = "your-key-here"

# Modify llm_manager.py to add your custom endpoint
```

### Batch Generate Multiple Profiles
```python
# Create a list of profiles
profiles = [
    {"role": "Student", "goal": "Software Engineer", ...},
    {"role": "Designer", "goal": "Full-Stack Dev", ...}
]

# Generate plans for all
for profile in profiles:
    # Set profile data
    # Generate all tabs
    # Export report
```

---

## 🎁 What Can Be Added Later

1. **Progress Dashboard**
   - Track learning milestones
   - Show completion percentage
   - Visualize skill growth

2. **Smart Recommendations**
   - Based on current job market
   - Based on user's location
   - Based on salary expectations

3. **Integration with Job Sites**
   - Find relevant job listings
   - Get salary info
   - See required skills

4. **Community Features**
   - Share career plans
   - Find study partners
   - Accountability buddies

5. **Dark Mode**
   - Easy on the eyes
   - Reduce blue light

6. **Multi-language Support**
   - Spanish, Hindi, Chinese, etc.

7. **Mobile Companion**
   - iOS/Android app
   - Sync with desktop

8. **AI Interview Prep**
   - Practice mock interviews
   - Get feedback
   - Track improvement

---

## 📞 FAQs

**Q: Do I need an API key?**
A: No! Default FREE API works without any key. Keys are optional.

**Q: Can I use this offline?**
A: Yes! Use Ollama for completely offline AI.

**Q: Is my data secure?**
A: Yes! Everything stored locally on your computer. Never sent anywhere.

**Q: How much does it cost?**
A: Absolutely FREE! Free API, free app, free storage.

**Q: Can I modify the app?**
A: Yes! Source code is yours to customize.

**Q: Can I share my career plans?**
A: Yes! Export as TXT and share with anyone.

**Q: Does it work on Mac/Linux?**
A: Yes! Python and PyQt5 work on all platforms.

---

## 🎯 Next Steps

1. **Install**: `pip install -r requirements.txt`
2. **Run**: `python main.py`
3. **Create Profile**: Fill out the profile tab
4. **Generate Plan**: Click through all tabs
5. **Export**: Download your complete career plan
6. **Share**: Send to friends or mentors
7. **Customize**: Modify for your needs

---

## 💡 Pro Tips

1. **Detailed Input = Better Output**
   - The more detailed your skills and interests, the better the recommendations

2. **Complete All Tabs**
   - Each tab builds on previous ones
   - Complete in order for best results

3. **Export Regularly**
   - Save your plans
   - Share with mentors
   - Track changes over time

4. **Customize the Dropdowns**
   - Add your own professions
   - Add your own languages
   - Add your own interests

5. **Use Custom API**
   - If default is slow, add your own key
   - Ollama is fastest (runs locally)

---

## 🏁 You're Ready!

Everything is ready to use. No setup required beyond installing Python dependencies.

```bash
pip install -r requirements.txt
python main.py
```

**Enjoy your personal AI career coach!** 🚀

---

**CareerPilot AI - Desktop Edition**
*Your Path to Your Dream Career Starts Here*

Made with ❤️ for beginners and professionals alike
Completely free, forever.
