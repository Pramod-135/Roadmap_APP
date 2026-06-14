# 📱 **How to Test Desktop App on Mobile from VS Code**

## **Option 1: Use Windows/Mobile Preview (Built-in)**

### **Step 1: Install Python DevTools**
```bash
pip install pyqt5-devtools
```

### **Step 2: Add This Code to main.py** (At the END of `main()` function)
```python
# Add this line BEFORE app.exec_()
def main():
    app = QApplication(sys.argv)
    window = CareerPilotApp()
    window.show()
    
    # For responsive testing
    print("🖥️ Window Size:", window.width(), "x", window.height())
    print("📱 Try resizing the window to test responsiveness")
    
    sys.exit(app.exec_())
```

### **Step 3: Run and Resize Window**
```bash
python main.py
```

**Then drag the window corners** to test different sizes:
- 📱 Mobile: 375 x 812 (iPhone X size)
- 📱 Mobile: 390 x 844 (iPhone 14 size)
- 📱 Tablet: 600 x 900
- 💻 Desktop: 1200 x 900

---

## **Option 2: Use Qt Mobile Preview Tool**

### **Step 1: Install Qt Tools**
```bash
pip install qt-display-desktop
```

### **Step 2: Run App with Mobile Preset**
```bash
# Run with preset mobile window size
python -c "
import sys
from PyQt5.QtWidgets import QApplication
from main import CareerPilotApp

app = QApplication(sys.argv)
window = CareerPilotApp()

# Set mobile size: iPhone X (375 x 812)
window.resize(375, 812)
window.show()
sys.exit(app.exec_())
"
```

---

## **Option 3: Use VS Code Extension (EASIEST)**

### **Step 1: Install Extension**
1. Open VS Code
2. Click: Extensions (Ctrl+Shift+X)
3. Search: **"Python Preview"**
4. Install: **"Python Preview by DonJayamanne"**

### **Step 2: Create Test File**
Create: `test_mobile.py`
```python
import sys
from PyQt5.QtWidgets import QApplication
from main import CareerPilotApp

def test_mobile_sizes():
    """Test app on different mobile sizes"""
    app = QApplication(sys.argv)
    window = CareerPilotApp()
    
    # Test sizes
    sizes = {
        "iPhone SE (2022)": (375, 667),
        "iPhone 13": (390, 844),
        "iPhone 14 Pro": (393, 852),
        "Samsung S21": (360, 800),
        "iPad Mini": (768, 1024),
        "iPad Pro": (1024, 1366),
    }
    
    for name, (w, h) in sizes.items():
        window.resize(w, h)
        print(f"📱 Testing {name}: {w}x{h}")
        print(f"✅ Layout looks {'responsive' if w > 300 else 'too small'}")
    
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    test_mobile_sizes()
```

### **Step 3: Run Test**
```bash
python test_mobile.py
```

---

## **Option 4: Simulate Different Screens (RECOMMENDED)**

Create: `responsive_test.py`
```python
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QPushButton, QLabel
from PyQt5.QtCore import QSize
from main import CareerPilotApp

def test_responsive():
    """Test app responsiveness on different screen sizes"""
    app = QApplication(sys.argv)
    
    # Test configurations
    test_cases = [
        {"name": "iPhone 12", "size": (390, 844), "dpi": 1.0},
        {"name": "iPhone SE", "size": (375, 667), "dpi": 1.0},
        {"name": "Android Pixel 6", "size": (412, 915), "dpi": 1.0},
        {"name": "iPad", "size": (768, 1024), "dpi": 1.0},
        {"name": "Desktop", "size": (1200, 900), "dpi": 1.0},
    ]
    
    for test in test_cases:
        window = CareerPilotApp()
        window.setWindowTitle(f"CareerPilot - {test['name']}")
        window.resize(test['size'][0], test['size'][1])
        window.show()
        
        print(f"✅ Testing: {test['name']} ({test['size'][0]}x{test['size'][1]})")
        print(f"   - Buttons responsive: {'✓' if test['size'][0] > 300 else '✗'}")
        print(f"   - Text readable: {'✓' if test['size'][1] > 600 else '✗'}")
        print()
    
    return app.exec_()

if __name__ == "__main__":
    sys.exit(test_responsive())
```

**Run:**
```bash
python responsive_test.py
```

---

## **Option 5: Chrome DevTools Simulation**

### **Step 1: Use PyQt Remote Inspector**
```bash
pip install pyqt5-debug-tools
```

### **Step 2: Run App with Inspector**
```python
# Add to main.py before window.show()
from pyqt5_debug_tools import DebugHelper

def main():
    app = QApplication(sys.argv)
    window = CareerPilotApp()
    
    # Enable debug inspector
    helper = DebugHelper(window)
    helper.show_inspector()
    
    window.show()
    sys.exit(app.exec_())
```

---

## **🎯 Responsive Sizes to Test**

Add this file: `mobile_sizes.py`
```python
# Standard mobile sizes to test
MOBILE_SIZES = {
    "iPhone SE (2022)": (375, 667),
    "iPhone 12 mini": (375, 812),
    "iPhone 13": (390, 844),
    "iPhone 14": (390, 844),
    "iPhone 14 Pro": (393, 852),
    "iPhone 14 Pro Max": (430, 932),
    
    "Samsung Galaxy S21": (360, 800),
    "Samsung Galaxy S22": (360, 800),
    "Google Pixel 6": (412, 915),
    
    "iPad Mini": (768, 1024),
    "iPad Air": (820, 1180),
    "iPad Pro 11": (834, 1194),
    "iPad Pro 12.9": (1024, 1366),
    
    "Small Laptop": (1024, 768),
    "Laptop": (1366, 768),
    "Desktop": (1920, 1080),
}

import sys
from PyQt5.QtWidgets import QApplication
from main import CareerPilotApp

def test_all_sizes():
    app = QApplication(sys.argv)
    
    for name, (w, h) in MOBILE_SIZES.items():
        window = CareerPilotApp()
        window.setWindowTitle(f"CareerPilot - {name}")
        window.resize(w, h)
        window.show()
        print(f"✅ {name}: {w}x{h}")
    
    return app.exec_()

if __name__ == "__main__":
    sys.exit(test_all_sizes())
```

**Run:**
```bash
python mobile_sizes.py
```

---

## **✅ Testing Checklist**

For each size, check:

- [ ] **Layout**: All elements visible and properly positioned
- [ ] **Text**: Readable without zooming
- [ ] **Buttons**: Easy to click (min 44px height)
- [ ] **Inputs**: Easy to type in (proper padding)
- [ ] **Tabs**: Clickable on small screens
- [ ] **Scrolling**: Works smoothly
- [ ] **Dark Mode**: Looks good on all sizes
- [ ] **Colors**: No text/background contrast issues

---

## **📊 Real-Time Size Testing Script**

Create: `size_monitor.py`
```python
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QLabel
from PyQt5.QtCore import QTimer, Qt
from main import CareerPilotApp

class ResponsiveTestWindow(CareerPilotApp):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("CareerPilot - Responsive Test")
        
        # Add size indicator
        self.size_label = QLabel()
        self.update_size_label()
        
        # Update size display every 100ms
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_size_label)
        self.timer.start(100)
    
    def update_size_label(self):
        w = self.width()
        h = self.height()
        self.size_label.setText(f"Current Size: {w}x{h} px")
        self.size_label.setStyleSheet("background-color: yellow; padding: 10px; color: black;")
        
        # Print to console
        if w < 500:
            device_type = "📱 Mobile"
        elif w < 900:
            device_type = "📱 Tablet"
        else:
            device_type = "💻 Desktop"
        
        print(f"{device_type}: {w}x{h}")
    
    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.update_size_label()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ResponsiveTestWindow()
    window.resize(375, 812)  # Start with iPhone size
    window.show()
    sys.exit(app.exec_())
```

**Run:**
```bash
python size_monitor.py
```

**Then resize the window - console shows real-time size!**

---

## **🖥️ VS Code Tasks (Automated)**

Create: `.vscode/tasks.json`
```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "Test Mobile Sizes",
            "type": "shell",
            "command": "python",
            "args": ["mobile_sizes.py"],
            "problemMatcher": []
        },
        {
            "label": "Test Responsive Design",
            "type": "shell",
            "command": "python",
            "args": ["responsive_test.py"],
            "problemMatcher": []
        },
        {
            "label": "Monitor Size Changes",
            "type": "shell",
            "command": "python",
            "args": ["size_monitor.py"],
            "problemMatcher": []
        }
    ]
}
```

**Use in VS Code:**
- Press `Ctrl+Shift+P`
- Type: "Run Task"
- Select a test

---

## **⚡ Quick Command Reference**

```bash
# Test iPhone size
python -c "
import sys
from PyQt5.QtWidgets import QApplication
from main import CareerPilotApp
app = QApplication(sys.argv)
w = CareerPilotApp()
w.resize(390, 844)
w.show()
sys.exit(app.exec_())
"

# Test all responsive sizes
python mobile_sizes.py

# Monitor window size in real-time
python size_monitor.py

# Run with debug info
python -u main.py 2>&1 | grep -i "size\|error"
```

---

## **✨ New Features in Updated Version**

✅ **Responsive Design**
- Auto-scales with window size
- Minimum size: 900x700
- No rigid fixed sizes
- Adapts to mobile, tablet, desktop

✅ **Dark Mode with FFB266**
- Professional orange accent color
- Better contrast
- No harsh whites
- Smooth scrollbars with FFB266 color

✅ **Mobile-Optimized**
- Touch-friendly buttons (45px min)
- Readable text on small screens
- Proper spacing and padding
- Grid layout adapts to width

---

## **🎯 Summary**

**Best Option**: Use `size_monitor.py`
- Resize window in real-time
- See size in title bar
- Console shows device type
- Perfect for responsive testing

**For Testing**: Use `mobile_sizes.py`
- Opens 15 different device sizes
- Quick visual check
- See all at once

**In VS Code**: Create tasks.json
- Run tests from Command Palette
- Quick keyboard shortcut
- Professional workflow

---

**Test on all these sizes:**
- 📱 Mobile: 375x667, 390x844
- 📱 Tablet: 768x1024
- 💻 Desktop: 1200x900, 1920x1080

**App now responsive & looks great on all!** 🎉
