"""
Test CareerPilot on Different Mobile Device Sizes
Opens the app in multiple standard device dimensions
"""

import sys
from PyQt5.QtWidgets import QApplication
from main import CareerPilotApp


# Standard device sizes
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


def test_all_sizes():
    """Test app on all standard device sizes"""
    app = QApplication(sys.argv)
    
    print("🚀 Testing CareerPilot on Different Device Sizes")
    print("=" * 60)
    
    for name, (width, height) in MOBILE_SIZES.items():
        window = CareerPilotApp()
        window.setWindowTitle(f"CareerPilot - {name} ({width}x{height})")
        window.resize(width, height)
        window.show()
        
        # Determine device type
        if width < 500:
            device_type = "📱 Mobile"
        elif width < 900:
            device_type = "📱 Tablet"
        else:
            device_type = "💻 Desktop"
        
        # Print status
        responsive = "✅ Responsive" if height > 500 else "⚠️ May be cramped"
        print(f"{device_type} | {name:25} | {width:4}x{height:4} | {responsive}")
    
    print("=" * 60)
    print("All windows opened! Close them to exit.")
    return app.exec_()


if __name__ == "__main__":
    sys.exit(test_all_sizes())
