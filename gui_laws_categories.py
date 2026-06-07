from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QScrollArea, QLabel, 
                             QFrame, QHBoxLayout, QPushButton, QDialog,
                             QGridLayout, QSizePolicy, QDialogButtonBox,
                             QApplication)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QDesktopServices, QPixmap, QColor
from PyQt5.QtCore import QUrl
from database import Database
from config import LAW_CATEGORIES, CURRENT_YEAR

class LawCategoryDialog(QDialog):
    """Dialog showing real-time laws for a specific category of the current year."""

    def __init__(self, category_key, category_name, parent=None):
        super().__init__(parent)
        self.category_key = category_key
        self.category_name = category_name
        self.db = Database()
        self.setWindowTitle(f"Real-time Laws: {category_name} - {CURRENT_YEAR}")
        self.setMinimumSize(700, 500)
        self.setStyleSheet("""
            QDialog {
                background-color: #f5f5f5;
            }
        """)
        self.setup_ui()
        self.load_laws()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)

        # Header
        header = QFrame()
        header.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #1a1a2e, stop:1 #4a90d9);
                border-radius: 10px;
                padding: 16px;
            }
        """)
        header_layout = QHBoxLayout(header)
        
        title_label = QLabel(f"⚖️ {self.category_name}")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title_label.setStyleSheet("color: white;")
        
        year_badge = QLabel(f"📅 {CURRENT_YEAR}")
        year_badge.setStyleSheet("""
            QLabel {
                color: #FFD700;
                font-size: 14px;
                font-weight: bold;
                background-color: rgba(255, 215, 0, 0.15);
                padding: 4px 16px;
                border-radius: 14px;
                border: 1px solid #FFD700;
            }
        """)
        
        self.count_label = QLabel("0 laws")
        self.count_label.setFont(QFont("Segoe UI", 11))
        self.count_label.setStyleSheet("color: #b0c4de;")
        
        header_layout.addWidget(title_label)
        header_layout.addSpacing(12)
        header_layout.addWidget(year_badge)
        header_layout.addStretch()
        header_layout.addWidget(self.count_label)
        
        layout.addWidget(header)

        # Scroll area for laws
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background: transparent;
            }
            QScrollBar:vertical {
                background: #e0e0e0;
                width: 8px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical {
                background: #4a90d9;
                border-radius: 4px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: #357abd;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setSpacing(8)
        self.scroll_layout.setContentsMargins(0, 8, 0, 8)
        self.scroll_layout.addStretch()
        
        scroll.setWidget(self.scroll_content)
        layout.addWidget(scroll, 1)

        # Close button
        btn_layout = QHBoxLayout()
        close_btn = QPushButton("✕ Close")
        close_btn.setFixedWidth(120)
        close_btn.setFixedHeight(36)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                border-radius: 18px;
                font-size: 12px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
        """)
        close_btn.clicked.connect(self.close)
        
        btn_layout.addStretch()
        btn_layout.addWidget(close_btn)
        layout.addLayout(btn_layout)

    def load_laws(self):
        """Load and display laws for this category."""
        # First remove old law cards
        self._clear_law_cards()
        
        # Get laws for this category
        laws = self.db.get_laws(category=self.category_key, year=CURRENT_YEAR)
        
        if not laws:
            # Try getting without year filter
            laws = self.db.get_laws(category=self.category_key, limit=50)
        
        self.count_label.setText(f"{len(laws)} laws")
        
        if not laws:
            empty = QLabel(f"No laws found for {self.category_name} yet.\nLaws will be fetched in the background automatically.")
            empty.setAlignment(Qt.AlignCenter)
            empty.setStyleSheet("color: #999; font-size: 14px; padding: 40px;")
            self.scroll_layout.insertWidget(0, empty)
            return

        from gui_news_card import LawCard
        for law in laws:
            card = LawCard(law)
            self.scroll_layout.insertWidget(self.scroll_layout.count() - 1, card)

    def _clear_law_cards(self):
        """Remove existing law cards from layout."""
        while self.scroll_layout.count() > 1:
            item = self.scroll_layout.takeAt(0)
            if item and item.widget():
                item.widget().deleteLater()


class LawCategoryButton(QPushButton):
    """A clickable button representing a law category."""
    
    clicked_category = pyqtSignal(str, str)  # category_key, category_name

    def __init__(self, category_key, category_name, count=0, parent=None):
        super().__init__(parent)
        self.category_key = category_key
        self.category_name = category_name
        self.count = count
        self.setup_ui()

    def setup_ui(self):
        self.setText(f"⚖️ {self.category_name}\n📋 {self.count} laws")
        self.setMinimumHeight(90)
        self.setMinimumWidth(200)
        self.setCursor(Qt.PointingHandCursor)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        
        self.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                border: 2px solid #d0d7de;
                border-radius: 12px;
                padding: 16px;
                font-size: 13px;
                font-weight: bold;
                color: #1a1a2e;
                text-align: center;
            }
            QPushButton:hover {
                background-color: #e8f0fe;
                border: 2px solid #4a90d9;
            }
            QPushButton:pressed {
                background-color: #d0e0ff;
            }
        """)
        
        self.clicked.connect(self._emit_click)

    def _emit_click(self):
        self.clicked_category.emit(self.category_key, self.category_name)


class AllLawCategoriesTab(QWidget):
    """Tab showing all law categories as clickable buttons."""

    def __init__(self, db, realtime_manager, parent=None):
        super().__init__(parent)
        self.db = db
        self.realtime_manager = realtime_manager
        self.category_widgets = []
        self.open_dialogs = []
        self.setup_ui()
        
        # Start background thread for fetching all category laws
        self.realtime_manager.start_all_laws_thread(self.on_new_laws)

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Header
        header = QFrame()
        header.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #1a1a2e, stop:1 #4a90d9);
                padding: 16px;
                border-bottom: 2px solid #2a5f9e;
            }
        """)
        header_layout = QHBoxLayout(header)
        
        title_label = QLabel("📚 All Law Categories of India")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title_label.setStyleSheet("color: white;")
        
        self.info_label = QLabel("Click any category to view real-time laws")
        self.info_label.setFont(QFont("Segoe UI", 10))
        self.info_label.setStyleSheet("color: #b0c4de; padding-left: 10px;")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.info_label)

        # Scroll area for buttons
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #f5f5f5;
            }
            QScrollBar:vertical {
                background: #e0e0e0;
                width: 10px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #4a90d9;
                border-radius: 5px;
                min-height: 30px;
            }
            QScrollBar::handle:vertical:hover {
                background: #357abd;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        self.scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_content)
        self.scroll_layout.setSpacing(12)
        self.scroll_layout.setContentsMargins(24, 16, 24, 16)
        
        scroll.setWidget(self.scroll_content)
        
        # Status bar
        status_bar = QFrame()
        status_bar.setStyleSheet("QFrame { background-color: #eef1f5; padding: 6px; }")
        status_bar_layout = QHBoxLayout(status_bar)
        status_bar_layout.setContentsMargins(12, 4, 12, 4)
        self.status_label = QLabel("Ready. Click a category to explore laws.")
        self.status_label.setStyleSheet("color: #666; font-size: 10px;")
        status_bar_layout.addWidget(self.status_label)
        status_bar_layout.addStretch()

        layout.addWidget(header)
        layout.addWidget(scroll, 1)
        layout.addWidget(status_bar)

        # Populate category buttons
        self._populate_categories()

    def _populate_categories(self):
        """Create and display category buttons."""
        # Clear existing buttons
        for widget in self.category_widgets:
            self.scroll_layout.removeWidget(widget)
            widget.deleteLater()
        self.category_widgets.clear()

        # Get category counts from database
        cat_counts = {}
        try:
            cats = self.db.get_law_categories()
            for c in cats:
                cat_counts[c['category']] = c['count']
        except:
            pass

        # Create grid-like layout using rows of 3
        for i in range(0, len(LAW_CATEGORIES.items()), 3):
            row_widget = QWidget()
            row_layout = QHBoxLayout(row_widget)
            row_layout.setSpacing(12)
            row_layout.setContentsMargins(0, 0, 0, 0)
            
            for cat_key, cat_name in list(LAW_CATEGORIES.items())[i:i+3]:
                count = cat_counts.get(cat_key, 0)
                btn = LawCategoryButton(cat_key, cat_name, count)
                btn.clicked_category.connect(self._open_category_dialog)
                self.category_widgets.append(btn)
                row_layout.addWidget(btn, 1)
            
            # Add empty stretch to fill remaining space if less than 3
            remaining = 3 - len(list(LAW_CATEGORIES.items())[i:i+3])
            for _ in range(remaining):
                spacer = QWidget()
                spacer.setMinimumWidth(200)
                row_layout.addWidget(spacer, 1)
            
            self.scroll_layout.addWidget(row_widget)

        self.scroll_layout.addStretch()

    def _open_category_dialog(self, category_key, category_name):
        """Open a dialog showing laws for the selected category."""
        dialog = LawCategoryDialog(category_key, category_name, self)
        dialog.finished.connect(lambda: self._dialog_closed(dialog))
        dialog.show()
        self.open_dialogs.append(dialog)
        self.status_label.setText(f"📂 Opened: {category_name}")

    def _dialog_closed(self, dialog):
        """Clean up closed dialog reference."""
        if dialog in self.open_dialogs:
            self.open_dialogs.remove(dialog)
        self.status_label.setText("Ready. Click a category to explore laws.")

    def on_new_laws(self, category, count):
        """Called when new laws are fetched in background."""
        self.status_label.setText(f"📜 {count} new laws in {category}")
        # Update the info label count
        self.info_label.setText(f"✨ New updates available")
        
        # Refresh category display counts after a short delay
        QTimer.singleShot(2000, self._refresh_counts)

    def _refresh_counts(self):
        """Refresh the category count badges."""
        self._populate_categories()
        self.info_label.setText("Click any category to view real-time laws")

    def closeEvent(self, event):
        """Close all open dialogs on exit."""
        for dialog in self.open_dialogs:
            dialog.close()
        super().closeEvent(event)