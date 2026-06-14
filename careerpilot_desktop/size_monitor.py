"""
Real-time Responsive Size Monitor
Shows actual size as you resize the window
Great for testing responsive design
"""

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QLabel
from PyQt5.QtCore import QTimer, Qt
from main import CareerPilotApp


class ResponsiveTestWindow(CareerPilotApp):
    """CareerPilot with real-time size monitoring"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("CareerPilot - Responsive Test (Start: iPhone 390x844)")
        
        # Start with mobile size
        self.resize(390, 844)
        
        # Update title with size every 100ms
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_size_display)
        self.timer.start(100)
        
        print("🚀 Responsive Design Test Started!")
        print("📱 Window Size is displayed in title bar")
        print("💡 Resize the window to test different screen sizes")
        print()
        print("📏 Standard sizes to test:")
        print("   iPhone SE: 375x667")
        print("   iPhone 12/13: 390x844")
        print("   iPhone 14 Pro: 393x852")
        print("   iPad Mini: 768x1024")
        print("   Laptop: 1366x768")
        print("   Desktop: 1920x1080")
        print()

    def update_size_display(self):
        """Update window title with current size"""
        w = self.width()
        h = self.height()
        
        # Determine device type
        if w < 500:
            device_type = "📱 Mobile"
        elif w < 900:
            device_type = "📱 Tablet"
        else:
            device_type = "💻 Desktop"
        
        # Update title
        self.setWindowTitle(f"CareerPilot - {device_type}: {w}x{h}px")
        
    def resizeEvent(self, event):
        """Called when window is resized"""
        super().resizeEvent(event)
        w = self.width()
        h = self.height()
        
        # Print to console
        if w < 500:
            device = "📱 Mobile"
        elif w < 900:
            device = "📱 Tablet"
        else:
            device = "💻 Desktop"
        
        print(f"{device}: {w}x{h}px")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ResponsiveTestWindow()
    window.show()
    sys.exit(app.exec_())
