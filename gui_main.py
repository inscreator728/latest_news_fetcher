from PyQt5.QtWidgets import (QMainWindow, QTabWidget, QApplication, 
                             QMessageBox, QStatusBar, QLabel, QVBoxLayout,
                             QWidget, QHBoxLayout, QPushButton, QFrame)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont, QIcon, QPixmap
import sys
import os

from database import Database
from realtime import RealtimeManager
from gui_tech import TechNewsTab
from gui_world_econ import WorldEconomicsTab
from gui_finance import IndiaFinanceTab
from gui_laws_new import NewLawsTab
from gui_laws_business import BusinessLawsTab
from gui_laws_categories import AllLawCategoriesTab
from gui_all_laws import AllLawsTab
from gui_country_selector import CountryNewsTab
from gui_about import AboutTab
from config import APP_INFO


class MainWindow(QMainWindow):
    """Main application window with tabbed interface."""

    def __init__(self):
        super().__init__()
        self.db = Database()
        self.realtime_manager = RealtimeManager()
        self.status_timers = []
        self.setup_ui()
        self.setup_realtime()
        
        # Initial fetch after UI loads
        QTimer.singleShot(1000, self._initial_fetch)

    def setup_ui(self):
        self.setWindowTitle(f"{APP_INFO['name']} - Real-time News & Laws")
        self.setMinimumSize(1200, 750)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
        """)

        # Center widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ===== TOP BAR =====
        top_bar = QFrame()
        top_bar.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #0f0c29, stop:0.5 #1a1a2e, stop:1 #4a90d9);
                padding: 6px 16px;
                border-bottom: 2px solid #4a90d9;
            }
        """)
        top_bar.setFixedHeight(62)
        top_layout = QHBoxLayout(top_bar)
        top_layout.setContentsMargins(16, 2, 16, 2)

        # Logo image
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lrd.jpg")
        logo_label = QLabel()
        logo_label.setFixedSize(42, 42)
        logo_label.setAlignment(Qt.AlignCenter)
        
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            if not pixmap.isNull():
                scaled = pixmap.scaled(40, 40, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                logo_label.setPixmap(scaled)
                logo_label.setStyleSheet("border: 2px solid #FFD700; border-radius: 20px;")
            else:
                logo_label.setText("📡")
                logo_label.setStyleSheet("font-size: 28px;")
        else:
            logo_label.setText("📡")
            logo_label.setStyleSheet("font-size: 28px;")

        # App title
        title_label = QLabel(APP_INFO["name"])
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title_label.setStyleSheet("color: white; letter-spacing: 1px;")
        
        # Subtitle
        subtitle = QLabel("by LRD-TECH")
        subtitle.setFont(QFont("Segoe UI", 8))
        subtitle.setStyleSheet("color: #b0c4de; padding-left: 4px; padding-top: 8px;")

        # Global status badge
        self.global_status_label = QLabel("🟢 All Systems Live")
        self.global_status_label.setStyleSheet("""
            QLabel {
                color: #4CAF50;
                font-size: 11px;
                font-weight: bold;
                background-color: rgba(76, 175, 80, 0.1);
                padding: 4px 12px;
                border-radius: 12px;
                border: 1px solid #4CAF50;
            }
        """)

        top_layout.addWidget(logo_label)
        top_layout.addSpacing(8)
        top_layout.addWidget(title_label)
        top_layout.addWidget(subtitle)
        top_layout.addStretch()
        top_layout.addWidget(self.global_status_label)

        # ===== TAB WIDGET =====
        self.tab_widget = QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: none;
                background-color: #f5f5f5;
            }
            QTabBar::tab {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #f0f0f0, stop:1 #e0e0e0);
                padding: 10px 16px;
                font-size: 11px;
                font-weight: bold;
                color: #555;
                border: none;
                border-right: 1px solid #d0d0d0;
                min-width: 80px;
            }
            QTabBar::tab:selected {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #4a90d9, stop:1 #357abd);
                color: white;
                border-bottom: 3px solid #2a5f9e;
            }
            QTabBar::tab:hover:!selected {
                background: #e8e8e8;
            }
        """)

        # Create tabs
        self.tabs = {}

        # 1. Tech News
        self.tabs['tech'] = TechNewsTab(self.db)
        self.tab_widget.addTab(self.tabs['tech'], "💻 Tech")

        # 2. World & Economics (combined sub-tab)
        self.tabs['world_econ'] = WorldEconomicsTab(self.db, self.realtime_manager)
        self.tab_widget.addTab(self.tabs['world_econ'], "🌍 World & Econ")

        # 3. Country News (NEW - full world coverage)
        self.tabs['country_news'] = CountryNewsTab(self.db)
        self.tab_widget.addTab(self.tabs['country_news'], "🌐 By Country")

        # 4. India Finance
        self.tabs['finance'] = IndiaFinanceTab(self.db)
        self.tab_widget.addTab(self.tabs['finance'], "💰 India Finance")

        # 5. New Laws India
        self.tabs['new_laws'] = NewLawsTab(self.db)
        self.tab_widget.addTab(self.tabs['new_laws'], "⚖️ New Laws")

        # 6. Business Laws
        self.tabs['business_laws'] = BusinessLawsTab(self.db)
        self.tab_widget.addTab(self.tabs['business_laws'], "🏢 Business Laws")

        # 7. All Law Categories
        self.tabs['all_categories'] = AllLawCategoriesTab(self.db, self.realtime_manager)
        self.tab_widget.addTab(self.tabs['all_categories'], "📚 Law Categories")

        # 8. All Indian Laws (NEW - comprehensive list)
        self.tabs['all_laws'] = AllLawsTab(self.db)
        self.tab_widget.addTab(self.tabs['all_laws'], "📜 All Laws")

        # 9. About (NEW)
        self.tabs['about'] = AboutTab()
        self.tab_widget.addTab(self.tabs['about'], "ℹ️ About")

        main_layout.addWidget(top_bar)
        main_layout.addWidget(self.tab_widget, 1)

        # ===== STATUS BAR =====
        self.status_bar = self.statusBar()
        self.status_bar.setStyleSheet("""
            QStatusBar {
                background-color: #1a1a2e;
                color: #b0c4de;
                font-size: 11px;
                padding: 4px 12px;
                border-top: 1px solid #2a5f9e;
            }
        """)

        # Status widgets
        self.status_left = QLabel(f"📡 {APP_INFO['name']} | Real-time updates every 45s")
        self.status_left.setStyleSheet("color: #b0c4de;")
        
        self.status_db = QLabel("🗄️ DB: tech_updates.db")
        self.status_db.setStyleSheet("color: #b0c4de; padding-right: 16px;")
        
        self.status_time = QLabel("")
        self.status_time.setStyleSheet("color: #888; padding-right: 16px;")
        
        # Update clock
        self.clock_timer = QTimer()
        self.clock_timer.timeout.connect(self._update_clock)
        self.clock_timer.start(1000)
        self._update_clock()

        self.status_bar.addWidget(self.status_left)
        self.status_bar.addPermanentWidget(self.status_db)
        self.status_bar.addPermanentWidget(self.status_time)

    def setup_realtime(self):
        """Set up realtime polling threads for all news categories."""
        self.realtime_manager.start_news_thread('tech', self.tabs['tech'].on_new_data)
        self.realtime_manager.start_news_thread('finance_india', self.tabs['finance'].on_new_data)
        self.realtime_manager.start_laws_thread('new_laws', self.tabs['new_laws'].on_new_data)
        self.realtime_manager.start_laws_thread('business_laws', self.tabs['business_laws'].on_new_data)

    def _initial_fetch(self):
        """Trigger initial data population from database."""
        self.status_left.setText("📡 Fetching latest data...")
        
        # Load existing data from DB for each tab
        self.tabs['tech'].load_articles()
        self.tabs['finance'].load_articles()
        self.tabs['new_laws'].load_laws(category='new_laws')
        self.tabs['business_laws'].load_laws(category='business_laws')
        self.tabs['all_laws'].load_laws()
        
        QTimer.singleShot(500, lambda: self.status_left.setText(f"📡 {APP_INFO['name']} | Real-time updates every 45s"))

    def _update_clock(self):
        """Update the clock in the status bar."""
        from datetime import datetime
        current = datetime.now().strftime("%I:%M:%S %p")
        self.status_time.setText(f"🕐 {current}")

    def closeEvent(self, event):
        """Clean up resources on close."""
        reply = QMessageBox.question(
            self, 'Exit',
            f'Are you sure you want to exit {APP_INFO["name"]}?\nAll real-time updates will stop.',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            self.realtime_manager.stop_all()
            self.clock_timer.stop()
            self.db.close()
            event.accept()
        else:
            event.ignore()


def run_app():
    """Run the application."""
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())