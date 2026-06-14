"""
CareerPilot AI - Enhanced Desktop Application v2
Professional PyQt5-based desktop app with dark mode, colors, and responsive design
"""

import sys
import json
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.filterwarnings("ignore", message="sipPyTypeDict\(\) is deprecated.*", category=DeprecationWarning)

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTabWidget, QLabel, QLineEdit, QTextEdit, QComboBox, QPushButton,
    QSpinBox, QCheckBox, QProgressBar, QMessageBox, QScrollArea,
    QGridLayout
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer, QSize
from PyQt5.QtGui import QFont, QIcon, QPixmap, QColor, QPalette, QBrush
from PyQt5.QtCore import Qt

from utils.llm_manager import LLMManager
from utils.data_storage import DataStorage


def resolve_provider_id(provider_name: str) -> str:
    """Map UI provider labels to the IDs expected by LLMManager."""
    aliases = {
        "huggingface": "huggingface",
        "hugging face": "huggingface",
        "openai": "openai",
        "claude": "claude",
        "claude (anthropic)": "claude",
        "groq": "groq",
        "together": "together",
        "together ai": "together",
        "ollama": "ollama",
        "ollama (local)": "ollama",
        "custom": "custom",
        "custom api": "custom",
        "any api": "custom",
        "duckduckgo instant answers": "custom",
        "google custom search": "custom",
        "google gemini": "google",
        "gemini": "google",
        "google": "google",
        "github copilot": "copilot",
        "copilot": "copilot",
        "azure openai": "azure_openai",
        "azure": "azure_openai",
        "deepseek": "deepseek",
        "mistral": "mistral",
        "mistral ai": "mistral",
    }

    normalized = (provider_name or "").strip().lower()
    return aliases.get(normalized, normalized.replace(" ", "_"))


class WorkerThread(QThread):
    """Worker thread for AI operations"""
    progress = pyqtSignal(str)
    finished = pyqtSignal(dict)
    error = pyqtSignal(str)

    def __init__(self, llm_manager, agent_name, prompt, **kwargs):
        super().__init__()
        self.llm_manager = llm_manager
        self.agent_name = agent_name
        self.prompt = prompt
        self.kwargs = kwargs

    def run(self):
        try:
            self.progress.emit(f"🔄 {self.agent_name} is processing...")
            result = self.llm_manager.generate_response(self.prompt)
            self.finished.emit({
                "agent": self.agent_name,
                "result": result,
                "status": "success"
            })
        except Exception as e:
            self.error.emit(f"Error: {str(e)}")


class CareerPilotApp(QMainWindow):
    """Main Application Window - Enhanced with Dark Mode & Responsive Design"""

    def __init__(self):
        super().__init__()
        self.llm_manager = LLMManager()
        self.data_storage = DataStorage()
        self.current_data = {}
        self.dark_mode = False
        self.init_ui()
        self.apply_theme()
        self.load_saved_settings()

    def init_ui(self):
        """Initialize the user interface - Responsive Design"""
        self.setWindowTitle("CareerPilot AI - Your Career Coach")
        
        # Responsive window size
        screen = QApplication.primaryScreen()
        available_geometry = screen.availableGeometry()
        width = min(1200, int(available_geometry.width() * 0.9))
        height = min(900, int(available_geometry.height() * 0.9))
        
        self.setGeometry(
            (available_geometry.width() - width) // 2,
            (available_geometry.height() - height) // 2,
            width,
            height
        )
        
        # Allow window resizing
        self.setMinimumSize(900, 700)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(15)

        # Header with logo and title
        header = self.create_header()
        main_layout.addWidget(header)

        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet(self.get_tab_stylesheet())

        # Add tabs (removed mentorship)
        self.tab_profile = self.create_profile_tab()
        self.tab_roadmap = self.create_roadmap_tab()
        self.tab_projects = self.create_projects_tab()
        self.tab_resources = self.create_resources_tab()
        self.tab_settings = self.create_settings_tab()

        self.tabs.addTab(self.tab_profile, "📋 Profile")
        self.tabs.addTab(self.tab_roadmap, "🗺️ Roadmap")
        self.tabs.addTab(self.tab_projects, "🎯 Projects")
        self.tabs.addTab(self.tab_resources, "📚 Resources")
        self.tabs.addTab(self.tab_settings, "⚙️ Settings")

        main_layout.addWidget(self.tabs, 1)  # Stretch to fill space

        # Footer with theme toggle
        footer = self.create_footer()
        main_layout.addWidget(footer)

        central_widget.setLayout(main_layout)

    def create_header(self):
        """Create header section with custom branding"""
        header = QWidget()
        layout = QHBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        # Logo area (C symbol)
        logo_label = QLabel("🎓")
        logo_label.setFont(QFont("Arial", 48))
        layout.addWidget(logo_label)

        # Title and subtitle
        title_layout = QVBoxLayout()
        title = QLabel("CareerPilot AI")
        title.setFont(QFont("Arial", 28, QFont.Bold))
        subtitle = QLabel("Discover Your Career Path with AI Guidance")
        subtitle.setFont(QFont("Arial", 12))
        subtitle.setStyleSheet("color: #7f8c8d;")

        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)
        layout.addLayout(title_layout)
        layout.addStretch()

        header.setLayout(layout)
        header.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0f172a, stop:0.55 #1e3a8a, stop:1 #2563eb);
                color: #eff6ff;
                padding: 16px;
                border-radius: 12px;
                border: 1px solid #1d4ed8;
            }
        """)
        return header

    def create_footer(self):
        """Create footer with dark mode toggle"""
        footer = QWidget()
        layout = QHBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)

        # Dark mode toggle button
        self.theme_btn = QPushButton("🌙 Dark Mode")
        self.theme_btn.setMaximumWidth(150)
        self.theme_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                border: none;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
        """)
        self.theme_btn.clicked.connect(self.toggle_dark_mode)
        layout.addStretch()
        layout.addWidget(self.theme_btn)

        footer.setLayout(layout)
        footer.setStyleSheet("""
            QWidget {
                background-color: #eef4ff;
                padding: 10px;
                border-top: 1px solid #bfdbfe;
                border-radius: 8px;
            }
        """)
        return footer

    def create_profile_tab(self):
        """Create Profile tab with enhanced UI"""
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)

        # Title
        title = QLabel("📋 Tell Us About Yourself")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet("color: #2c3e50; margin-bottom: 10px;")
        layout.addWidget(title)

        # Scrollable content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background-color: transparent; }")
        
        scroll_widget = QWidget()
        grid = QGridLayout()
        grid.setSpacing(12)
        grid.setContentsMargins(0, 0, 0, 0)

        # Current Job
        grid.addWidget(QLabel("Current Job/Role:"), 0, 0)
        self.current_role = QLineEdit()
        self.current_role.setPlaceholderText("e.g., Student, Software Developer")
        self.current_role.setStyleSheet(self.get_input_stylesheet())
        self.current_role.setMinimumHeight(35)
        grid.addWidget(self.current_role, 0, 1)

        # Experience
        grid.addWidget(QLabel("Years of Experience:"), 1, 0)
        self.experience = QSpinBox()
        self.experience.setRange(0, 50)
        self.experience.setStyleSheet(self.get_input_stylesheet())
        self.experience.setMinimumHeight(35)
        grid.addWidget(self.experience, 1, 1)

        # Career Goal
        grid.addWidget(QLabel("Career Goal (Profession):"), 2, 0)
        self.profession = QComboBox()
        self.profession.addItems([
            "Software Engineer", "Data Scientist", "DevOps Engineer",
            "Full-Stack Developer", "Frontend Developer", "Backend Developer",
            "AI/ML Engineer", "Cloud Architect", "Product Manager",
            "Business Analyst", "UX/UI Designer", "Game Developer",
            "Mobile Developer", "Cybersecurity Expert", "Database Administrator",
            "Solutions Architect", "Technical Lead", "Other"
        ])
        self.profession.setStyleSheet(self.get_input_stylesheet())
        self.profession.setMinimumHeight(35)
        grid.addWidget(self.profession, 2, 1)

        # Programming Languages - MULTIPLE SELECTION
        grid.addWidget(QLabel("Programming Languages (Select All):"), 3, 0, 1, 2)

        self.language_checks = {}
        languages = [
            ("Python", "python"),
            ("JavaScript", "javascript"),
            ("Java", "java"),
            ("C++", "cpp"),
            ("C#", "csharp"),
            ("Go", "go"),
            ("Rust", "rust"),
            ("PHP", "php"),
            ("Swift", "swift"),
            ("Kotlin", "kotlin"),
            ("Ruby", "ruby"),
            ("TypeScript", "typescript"),
            ("R", "r"),
            ("Scala", "scala"),
            ("Elixir", "elixir"),
            ("Haskell", "haskell"),
        ]

        lang_layout = QVBoxLayout()
        for i, (lang, key) in enumerate(languages):
            if i % 4 == 0:
                row_layout = QHBoxLayout()
            check = QCheckBox(lang)
            check.setStyleSheet("color: #2c3e50; padding: 5px; min-width: 100px;")
            self.language_checks[key] = check
            row_layout.addWidget(check)
            if (i + 1) % 4 == 0 or i == len(languages) - 1:
                lang_layout.addLayout(row_layout)

        grid.addLayout(lang_layout, 4, 0, 1, 2)

        # Topics of Interest
        grid.addWidget(QLabel("Topics of Interest:"), 5, 0, 1, 2)
        topics_layout = QVBoxLayout()

        topics = [
            ("Web Development", "web"),
            ("Mobile Development", "mobile"),
            ("AI/Machine Learning", "ai_ml"),
            ("DevOps/Cloud", "devops"),
            ("Data Science", "data_science"),
            ("Cybersecurity", "security"),
            ("Game Development", "gaming"),
            ("Desktop Applications", "desktop"),
            ("Blockchain", "blockchain"),
            ("IoT", "iot")
        ]

        self.topic_checks = {}
        for label, key in topics:
            check = QCheckBox(label)
            check.setStyleSheet("color: #2c3e50; padding: 5px;")
            self.topic_checks[key] = check
            topics_layout.addWidget(check)

        grid.addLayout(topics_layout, 6, 0, 1, 2)

        # Study Time
        grid.addWidget(QLabel("Available Study Time/Week (hours):"), 7, 0)
        self.study_time = QSpinBox()
        self.study_time.setRange(5, 60)
        self.study_time.setValue(15)
        self.study_time.setStyleSheet(self.get_input_stylesheet())
        self.study_time.setMinimumHeight(35)
        grid.addWidget(self.study_time, 7, 1)

        # Current Skills
        grid.addWidget(QLabel("Current Skills (comma-separated):"), 8, 0, 1, 2)
        self.skills = QTextEdit()
        self.skills.setPlaceholderText("e.g., Python, HTML/CSS, React, Node.js, SQL")
        self.skills.setMaximumHeight(80)
        self.skills.setMinimumHeight(80)
        self.skills.setStyleSheet(self.get_input_stylesheet())
        grid.addWidget(self.skills, 9, 0, 1, 2)

        scroll_widget.setLayout(grid)
        scroll.setWidget(scroll_widget)
        layout.addWidget(scroll)

        # Analyze Button
        analyze_btn = QPushButton("🔍 Analyze My Profile")
        analyze_btn.setStyleSheet(self.get_button_stylesheet("#3498db", "#2980b9"))
        analyze_btn.setMinimumHeight(45)
        analyze_btn.setFont(QFont("Arial", 12, QFont.Bold))
        analyze_btn.clicked.connect(self.analyze_profile)
        layout.addWidget(analyze_btn)

        widget.setLayout(layout)
        return widget

    def create_roadmap_tab(self):
        """Create Learning Roadmap tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)

        title = QLabel("🗺️ Your Learning Roadmap")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet("color: #2c3e50; margin-bottom: 10px;")
        layout.addWidget(title)

        subtitle = QLabel("AI-generated 3-6 month learning plan based on your profile")
        subtitle.setFont(QFont("Arial", 11))
        subtitle.setStyleSheet("color: #7f8c8d; margin-bottom: 15px;")
        layout.addWidget(subtitle)

        self.roadmap_display = QTextEdit()
        self.roadmap_display.setReadOnly(True)
        self.roadmap_display.setStyleSheet(self.get_text_display_stylesheet())
        layout.addWidget(self.roadmap_display)

        generate_btn = QPushButton("🛣️ Generate My Roadmap")
        generate_btn.setStyleSheet(self.get_button_stylesheet("#27ae60", "#229954"))
        generate_btn.setMinimumHeight(45)
        generate_btn.setFont(QFont("Arial", 12, QFont.Bold))
        generate_btn.clicked.connect(self.generate_roadmap)
        layout.addWidget(generate_btn)

        widget.setLayout(layout)
        return widget

    def create_projects_tab(self):
        """Create Projects tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)

        title = QLabel("🎯 Recommended Projects")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet("color: #2c3e50; margin-bottom: 10px;")
        layout.addWidget(title)

        subtitle = QLabel("Portfolio-building projects tailored to your learning path")
        subtitle.setFont(QFont("Arial", 11))
        subtitle.setStyleSheet("color: #7f8c8d; margin-bottom: 15px;")
        layout.addWidget(subtitle)

        self.projects_display = QTextEdit()
        self.projects_display.setReadOnly(True)
        self.projects_display.setStyleSheet(self.get_text_display_stylesheet())
        layout.addWidget(self.projects_display)

        generate_btn = QPushButton("🚀 Find My Projects")
        generate_btn.setStyleSheet(self.get_button_stylesheet("#e74c3c", "#c0392b"))
        generate_btn.setMinimumHeight(45)
        generate_btn.setFont(QFont("Arial", 12, QFont.Bold))
        generate_btn.clicked.connect(self.generate_projects)
        layout.addWidget(generate_btn)

        widget.setLayout(layout)
        return widget

    def create_resources_tab(self):
        """Create Resources tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)

        title = QLabel("📚 Learning Resources")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet("color: #2c3e50; margin-bottom: 10px;")
        layout.addWidget(title)

        subtitle = QLabel("Free and premium resources curated for your learning path")
        subtitle.setFont(QFont("Arial", 11))
        subtitle.setStyleSheet("color: #7f8c8d; margin-bottom: 15px;")
        layout.addWidget(subtitle)

        self.resources_display = QTextEdit()
        self.resources_display.setReadOnly(True)
        self.resources_display.setStyleSheet(self.get_text_display_stylesheet())
        layout.addWidget(self.resources_display)

        generate_btn = QPushButton("🔗 Find Resources")
        generate_btn.setStyleSheet(self.get_button_stylesheet("#f39c12", "#e67e22"))
        generate_btn.setMinimumHeight(45)
        generate_btn.setFont(QFont("Arial", 12, QFont.Bold))
        generate_btn.clicked.connect(self.generate_resources)
        layout.addWidget(generate_btn)

        widget.setLayout(layout)
        return widget

    # SETTINGS TAB
    def create_settings_tab(self):
        """Create Settings tab"""
        widget = QWidget()
        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(12)

        title = QLabel("⚙️ Settings & Configuration")
        title.setFont(QFont("Arial", 16, QFont.Bold))
        title.setStyleSheet("color: #2c3e50; margin-bottom: 20px;")
        layout.addWidget(title)

        # API Configuration
        api_title = QLabel("🔑 API Configuration")
        api_title.setFont(QFont("Arial", 13, QFont.Bold))
        api_title.setStyleSheet("color: #3498db; margin-top: 10px; margin-bottom: 10px;")
        layout.addWidget(api_title)

        layout.addWidget(QLabel("✅ Default provider: HuggingFace (works with no key for demo use)."))
        layout.addWidget(QLabel("Status: You can override this with any API key or provider you prefer."))

        # Optional Custom API
        custom_title = QLabel("\n🔧 API Settings")
        custom_title.setFont(QFont("Arial", 13, QFont.Bold))
        custom_title.setStyleSheet("color: #e74c3c; margin-top: 20px; margin-bottom: 10px;")
        layout.addWidget(custom_title)

        layout.addWidget(QLabel("Choose any provider and paste its API key. Gemini, Copilot, Azure OpenAI, DeepSeek, Mistral, and other common APIs are supported."))

        layout.addWidget(QLabel("API Provider:"))
        self.api_provider = QComboBox()
        self.api_provider.addItems([
            "HuggingFace",
            "OpenAI",
            "Claude (Anthropic)",
            "Groq",
            "Together AI",
            "Google Gemini",
            "GitHub Copilot",
            "Azure OpenAI",
            "DeepSeek",
            "Mistral AI",
            "Ollama (Local)",
            "Custom API"
        ])
        self.api_provider.setStyleSheet(self.get_input_stylesheet())
        self.api_provider.setMinimumHeight(35)
        layout.addWidget(self.api_provider)

        layout.addWidget(QLabel("API Key (optional):"))
        self.api_key = QLineEdit()
        self.api_key.setEchoMode(QLineEdit.Password)
        self.api_key.setPlaceholderText("Paste your key here for the selected provider")
        self.api_key.setStyleSheet(self.get_input_stylesheet())
        self.api_key.setMinimumHeight(35)
        layout.addWidget(self.api_key)

        layout.addWidget(QLabel("Model (optional):"))
        self.api_model = QLineEdit()
        self.api_model.setPlaceholderText("e.g. gpt-4o-mini, mistral, llama-3.1-70b")
        self.api_model.setStyleSheet(self.get_input_stylesheet())
        self.api_model.setMinimumHeight(35)
        layout.addWidget(self.api_model)

        layout.addWidget(QLabel("Custom Endpoint URL (optional):"))
        self.api_endpoint = QLineEdit()
        self.api_endpoint.setPlaceholderText("Use for OpenAI-compatible or custom APIs")
        self.api_endpoint.setStyleSheet(self.get_input_stylesheet())
        self.api_endpoint.setMinimumHeight(35)
        layout.addWidget(self.api_endpoint)

        # Save Settings Button
        save_btn = QPushButton("💾 Save Settings")
        save_btn.setStyleSheet(self.get_button_stylesheet("#16a085", "#138d75"))
        save_btn.setMinimumHeight(40)
        save_btn.clicked.connect(self.save_settings)
        layout.addWidget(save_btn)

        # Export Button
        export_btn = QPushButton("📥 Export Complete Report")
        export_btn.setStyleSheet(self.get_button_stylesheet("#2c3e50", "#1a252f"))
        export_btn.setMinimumHeight(40)
        export_btn.clicked.connect(self.export_report)
        layout.addWidget(export_btn)

        layout.addStretch()

        widget.setLayout(layout)
        return widget

    # Action methods
    def analyze_profile(self):
        """Analyze user profile"""
        profile_data = {
            "role": self.current_role.text(),
            "experience": self.experience.value(),
            "profession": self.profession.currentText(),
            "languages": [k for k, v in self.language_checks.items() if v.isChecked()],
            "topics": [k for k, v in self.topic_checks.items() if v.isChecked()],
            "study_time": self.study_time.value(),
            "skills": self.skills.toPlainText()
        }

        self.current_data["profile"] = profile_data

        prompt = self.create_profile_prompt(profile_data)
        self.show_loading_message("Analyzing your profile...")
        self.worker = WorkerThread(self.llm_manager, "ProfileAgent", prompt)
        self.worker.finished.connect(self.on_profile_complete)
        self.worker.error.connect(self.on_error)
        self.worker.start()

    def generate_roadmap(self):
        """Generate learning roadmap"""
        if "profile" not in self.current_data:
            QMessageBox.warning(self, "Warning", "Please complete Profile tab first!")
            self.tabs.setCurrentIndex(0)
            return

        prompt = self.create_roadmap_prompt(self.current_data)
        self.show_loading_message("Generating your learning roadmap...")
        self.worker = WorkerThread(self.llm_manager, "RoadmapAgent", prompt)
        self.worker.finished.connect(lambda r: self.on_roadmap_complete(r))
        self.worker.error.connect(self.on_error)
        self.worker.start()

    def generate_projects(self):
        """Generate project recommendations"""
        if "roadmap" not in self.current_data:
            QMessageBox.warning(self, "Warning", "Please generate Roadmap first!")
            self.tabs.setCurrentIndex(1)
            return

        prompt = self.create_projects_prompt(self.current_data)
        self.show_loading_message("Finding your projects...")
        self.worker = WorkerThread(self.llm_manager, "ProjectAgent", prompt)
        self.worker.finished.connect(lambda r: self.on_projects_complete(r))
        self.worker.error.connect(self.on_error)
        self.worker.start()

    def generate_resources(self):
        """Generate resource recommendations"""
        if "projects" not in self.current_data:
            QMessageBox.warning(self, "Warning", "Please find Projects first!")
            self.tabs.setCurrentIndex(2)
            return

        prompt = self.create_resources_prompt(self.current_data)
        self.show_loading_message("Curating resources...")
        self.worker = WorkerThread(self.llm_manager, "ResourceAgent", prompt)
        self.worker.finished.connect(lambda r: self.on_resources_complete(r))
        self.worker.error.connect(self.on_error)
        self.worker.start()

    def on_profile_complete(self, result):
        """Handle profile analysis completion"""
        self.current_data["profile_result"] = result["result"]
        QMessageBox.information(self, "Success", "✅ Profile analyzed! Move to next tab.")

    def on_roadmap_complete(self, result):
        """Handle roadmap generation completion"""
        self.current_data["roadmap"] = result["result"]
        self.roadmap_display.setText(result["result"])
        QMessageBox.information(self, "Success", "✅ Roadmap generated!")

    def on_projects_complete(self, result):
        """Handle project recommendations completion"""
        self.current_data["projects"] = result["result"]
        self.projects_display.setText(result["result"])
        QMessageBox.information(self, "Success", "✅ Projects recommended!")

    def on_resources_complete(self, result):
        """Handle resources completion"""
        self.current_data["resources"] = result["result"]
        self.resources_display.setText(result["result"])
        QMessageBox.information(self, "Success", "✅ Resources curated!")

    def on_error(self, error_msg):
        """Handle error"""
        QMessageBox.critical(self, "Error", f"❌ {error_msg}")

    def show_loading_message(self, message):
        """Show loading message"""
        QMessageBox.information(self, "Processing", message)

    def load_saved_settings(self):
        """Restore saved API settings and apply them to the runtime manager."""
        settings = self.data_storage.load_settings()
        if not settings:
            return

        provider_label = settings.get("api_provider") or settings.get("provider") or "HuggingFace"
        api_key = (settings.get("api_key") or "").strip()
        endpoint = (settings.get("api_endpoint") or "").strip()
        model = (settings.get("api_model") or settings.get("model") or "").strip()

        if hasattr(self, "api_provider") and self.api_provider.count() > 0:
            if provider_label in [self.api_provider.itemText(i) for i in range(self.api_provider.count())]:
                self.api_provider.setCurrentText(provider_label)
            else:
                self.api_provider.setCurrentIndex(0)

        if hasattr(self, "api_key"):
            self.api_key.setText(api_key)
        if hasattr(self, "api_model"):
            self.api_model.setText(model)
        if hasattr(self, "api_endpoint"):
            self.api_endpoint.setText(endpoint)

        provider_id = resolve_provider_id(provider_label)
        self.llm_manager.set_api(provider_id, api_key, endpoint=endpoint or None, model=model or None)

    def save_settings(self):
        """Save user settings and apply them to the runtime manager."""
        provider_label = self.api_provider.currentText()
        provider_id = resolve_provider_id(provider_label)
        api_key = self.api_key.text().strip()
        endpoint = self.api_endpoint.text().strip() if hasattr(self, "api_endpoint") else ""
        model = self.api_model.text().strip() if hasattr(self, "api_model") else ""

        self.llm_manager.set_api(provider_id, api_key, endpoint=endpoint or None, model=model or None)

        settings = {
            "api_provider": provider_label,
            "api_provider_id": provider_id,
            "api_key": api_key,
            "api_endpoint": endpoint,
            "api_model": model,
        }
        self.data_storage.save_settings(settings)
        QMessageBox.information(self, "Success", "✅ Settings saved!")

    def export_report(self):
        """Export complete report"""
        if not self.current_data:
            QMessageBox.warning(self, "Warning", "No data to export yet!")
            return

        report = self.data_storage.generate_report(self.current_data)
        filename = self.data_storage.save_report(report)
        if filename:
            QMessageBox.information(self, "Success", f"✅ Report exported to:\n{filename}")
        else:
            QMessageBox.critical(self, "Error", "❌ Failed to export report")

    def toggle_dark_mode(self):
        """Toggle dark mode"""
        self.dark_mode = not self.dark_mode
        self.apply_theme()
        self.theme_btn.setText("☀️ Light Mode" if self.dark_mode else "🌙 Dark Mode")

    def apply_theme(self):
        """Apply light or dark theme"""
        if self.dark_mode:
            self.setStyleSheet(self.get_dark_stylesheet())
        else:
            self.setStyleSheet(self.get_light_stylesheet())

    # Prompt creation methods
    def create_profile_prompt(self, data):
        """Create profile analysis prompt"""
        languages = ", ".join(data["languages"]) if data["languages"] else "Not specified"
        topics = ", ".join(data["topics"]) if data["topics"] else "Not specified"
        
        return f"""Analyze this user's career profile comprehensively:
        
Current Role: {data['role']}
Experience: {data['experience']} years
Career Goal: {data['profession']}
Programming Languages: {languages}
Topics of Interest: {topics}
Study Time Available: {data['study_time']} hours/week
Current Skills: {data['skills']}

Provide a detailed analysis including:
1. Skill Assessment (categorize by level: Beginner, Intermediate, Advanced)
2. Career Readiness Score (0-100)
3. Key Strengths (top 3 skills)
4. Areas to Improve (critical gaps)
5. Career Trajectory (current stage and progression)
6. Personalized insights based on selected languages and interests
"""

    def create_roadmap_prompt(self, data):
        """Create roadmap prompt"""
        return f"""Based on this profile: {data['profile']}
        
Create a comprehensive 3-6 month learning roadmap with:
1. Learning Phases (progressive stages)
2. Key Topics per Phase
3. Skills to Develop (technical and soft skills)
4. Time Allocation (how to use {data['profile']['study_time']} hours/week)
5. Milestones & Checkpoints (progress validation)
6. Language-specific focus areas based on selected languages
"""

    def create_projects_prompt(self, data):
        """Create projects prompt"""
        return f"""Based on this roadmap: {data.get('roadmap', 'N/A')}
        
Recommend 5-7 portfolio-building projects with:
1. Project Name & Description
2. Skills Applied (from the roadmap)
3. Difficulty Level (Beginner/Intermediate/Advanced)
4. Estimated Duration
5. Required Tech Stack
6. Why it's valuable for career growth
7. How to showcase it on GitHub/Portfolio
"""

    def create_resources_prompt(self, data):
        """Create resources prompt"""
        return f"""Based on roadmap and projects, curate learning resources:
        
Provide:
1. FREE Resources (priority - courses, tutorials, docs, YouTube)
2. Community Platforms (Stack Overflow, Reddit, Discord communities)
3. Open-Source Projects to Study
4. Recommended Books/Articles
5. PAID Resources (optional high-quality options)

Format each resource with:
- Title & URL
- Estimated learning hours
- Level (Beginner/Intermediate/Advanced)
- Why it's valuable for this path
"""

    # Stylesheet methods
    def get_input_stylesheet(self):
        """Get stylesheet for input fields"""
        if self.dark_mode:
            return """
                QLineEdit, QTextEdit, QComboBox, QSpinBox {
                    background-color: #1a1a1a;
                    color: #e0e0e0;
                    border: 2px solid #2a2a2a;
                    border-radius: 6px;
                    padding: 8px;
                    font-size: 11px;
                    selection-background-color: #FFB266;
                }
                QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
                    border: 2px solid #FFB266;
                    background-color: #1f1f1f;
                }
                QComboBox::drop-down {
                    border-left: 1px solid #2a2a2a;
                    background-color: #252525;
                }
                QComboBox::down-arrow {
                    color: #FFB266;
                }
            """
        else:
            return """
                QLineEdit, QTextEdit, QComboBox, QSpinBox {
                    background-color: white;
                    color: #2c3e50;
                    border: 2px solid #bdc3c7;
                    border-radius: 6px;
                    padding: 8px;
                    font-size: 11px;
                }
                QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
                    border: 2px solid #3498db;
                    background-color: #ecf0f1;
                }
            """

    def get_button_stylesheet(self, color, hover_color):
        """Get stylesheet for buttons"""
        return f"""
            QPushButton {{
                background-color: {color};
                color: white;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
                border: none;
            }}
            QPushButton:hover {{
                background-color: {hover_color};
            }}
            QPushButton:pressed {{
                background-color: {hover_color};
                padding: 12px 18px;
            }}
        """

    def get_text_display_stylesheet(self):
        """Get stylesheet for text display areas"""
        if self.dark_mode:
            return """
                QTextEdit {
                    background-color: #1a1a1a;
                    color: #e0e0e0;
                    border: 2px solid #2a2a2a;
                    border-radius: 6px;
                    padding: 10px;
                    font-family: 'Courier New';
                    font-size: 10px;
                    selection-background-color: #FFB266;
                }
            """
        else:
            return """
                QTextEdit {
                    background-color: #f8f9fa;
                    color: #2c3e50;
                    border: 2px solid #dee2e6;
                    border-radius: 6px;
                    padding: 10px;
                    font-family: 'Courier New';
                    font-size: 10px;
                }
            """

    def get_tab_stylesheet(self):
        """Get stylesheet for tabs"""
        if self.dark_mode:
            return """
                QTabWidget::pane { 
                    border: 1px solid #1a1a1a; 
                    background-color: #0d0d0d;
                }
                QTabBar::tab {
                    background-color: #1a1a1a;
                    color: #b0b0b0;
                    padding: 10px 25px;
                    margin-right: 3px;
                    border: 1px solid #252525;
                    border-radius: 6px 6px 0 0;
                    font-weight: 500;
                }
                QTabBar::tab:hover {
                    background-color: #252525;
                    color: #FFB266;
                }
                QTabBar::tab:selected {
                    background-color: #FFB266;
                    color: #0d0d0d;
                    font-weight: bold;
                }
            """
        else:
            return """
                QTabWidget::pane { border: 1px solid #ddd; }
                QTabBar::tab {
                    background-color: #f0f0f0;
                    color: #2c3e50;
                    padding: 10px 25px;
                    margin-right: 2px;
                    border: 1px solid #ddd;
                    border-radius: 6px 6px 0 0;
                    font-weight: 500;
                }
                QTabBar::tab:selected {
                    background-color: #3498db;
                    color: white;
                    font-weight: bold;
                }
                QTabBar::tab:hover {
                    background-color: #2980b9;
                    color: white;
                }
            """

    def get_light_stylesheet(self):
        """Get complete light theme stylesheet"""
        return """
            QMainWindow {
                background-color: #eef4ff;
            }
            QWidget {
                background-color: #eef4ff;
                color: #172554;
            }
            QLabel {
                color: #172554;
            }
            QCheckBox {
                color: #172554;
            }
            QScrollArea, QTextEdit, QLineEdit, QComboBox, QSpinBox {
                background-color: #ffffff;
                border: 1px solid #bfdbfe;
                border-radius: 8px;
                color: #172554;
            }
            QTabBar::tab:selected {
                background-color: #2563eb;
                color: #ffffff;
            }
            QTabBar::tab:hover {
                background-color: #bfdbfe;
                color: #1e3a8a;
            }
        """

    def get_dark_stylesheet(self):
        """Get complete dark theme stylesheet with FFB266 accent color"""
        return """
            QMainWindow {
                background-color: #0d0d0d;
            }
            QWidget {
                background-color: #0d0d0d;
                color: #e0e0e0;
            }
            QLabel {
                color: #e0e0e0;
            }
            QCheckBox {
                color: #e0e0e0;
            }
            QTabWidget::pane { 
                border: 1px solid #1a1a1a; 
                background-color: #0d0d0d;
            }
            QTabBar::tab {
                background-color: #1a1a1a;
                color: #b0b0b0;
                padding: 10px 25px;
                margin-right: 3px;
                border: 1px solid #252525;
                border-radius: 6px 6px 0 0;
                font-weight: 500;
            }
            QTabBar::tab:hover {
                background-color: #252525;
                color: #FFB266;
            }
            QTabBar::tab:selected {
                background-color: #FFB266;
                color: #0d0d0d;
                font-weight: bold;
            }
            QLineEdit, QTextEdit, QComboBox, QSpinBox {
                background-color: #1a1a1a;
                color: #e0e0e0;
                border: 2px solid #2a2a2a;
                border-radius: 6px;
                padding: 8px;
                selection-background-color: #FFB266;
            }
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
                border: 2px solid #FFB266;
                background-color: #1f1f1f;
            }
            QComboBox::drop-down {
                border-left: 1px solid #2a2a2a;
                background-color: #252525;
            }
            QComboBox::down-arrow {
                color: #FFB266;
            }
            QScrollBar:vertical {
                background-color: #1a1a1a;
                width: 12px;
                border: 1px solid #2a2a2a;
                border-radius: 6px;
            }
            QScrollBar::handle:vertical {
                background-color: #FFB266;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #ffc966;
            }
            QMessageBox {
                background-color: #0d0d0d;
            }
            QMessageBox QLabel {
                color: #e0e0e0;
            }
            QMessageBox QPushButton {
                background-color: #FFB266;
                color: #0d0d0d;
                padding: 6px 20px;
                border-radius: 4px;
                border: none;
                font-weight: bold;
                min-width: 60px;
            }
            QMessageBox QPushButton:hover {
                background-color: #ffc966;
            }
        """


def main():
    app = QApplication(sys.argv)
    window = CareerPilotApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
