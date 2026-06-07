from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QScrollArea, QLabel,
                             QFrame, QHBoxLayout, QPushButton, QLineEdit,
                             QSizePolicy)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
from database import Database
from config import LAW_CATEGORIES

class AllLawsTab(QWidget):
    """Tab displaying ALL comprehensive Indian laws with search functionality."""

    def __init__(self, db, parent=None):
        super().__init__(parent)
        self.db = db
        self.all_laws = []
        self.filtered_laws = []
        self.card_widgets = []
        self.setup_ui()
        self.load_laws()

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
        
        title_label = QLabel("📜 All Laws of India")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title_label.setStyleSheet("color: white;")
        
        self.count_label = QLabel("0 laws")
        self.count_label.setFont(QFont("Segoe UI", 10))
        self.count_label.setStyleSheet("color: #b0c4de; padding-left: 10px;")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.count_label)

        # Search bar
        search_frame = QFrame()
        search_frame.setStyleSheet("QFrame { background-color: #eef1f5; padding: 8px; border-bottom: 1px solid #ddd; }")
        search_layout = QHBoxLayout(search_frame)
        search_layout.setContentsMargins(16, 6, 16, 6)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("🔍 Search laws by title, category, or keywords...")
        self.search_input.setStyleSheet("""
            QLineEdit {
                padding: 8px 16px;
                border: 2px solid #ccc;
                border-radius: 20px;
                font-size: 13px;
                background-color: white;
            }
            QLineEdit:focus {
                border: 2px solid #4a90d9;
            }
        """)
        self.search_input.textChanged.connect(self._filter_laws)
        
        search_layout.addWidget(self.search_input)

        # Scroll area for laws
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.scroll_area.setStyleSheet("""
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
        self.scroll_layout.setSpacing(6)
        self.scroll_layout.setContentsMargins(12, 12, 12, 12)
        self.scroll_layout.addStretch()

        self.scroll_area.setWidget(self.scroll_content)

        # Status bar
        status_bar = QFrame()
        status_bar.setStyleSheet("QFrame { background-color: #eef1f5; padding: 6px; }")
        status_bar_layout = QHBoxLayout(status_bar)
        status_bar_layout.setContentsMargins(12, 4, 12, 4)
        self.status_label = QLabel("All Indian laws loaded from comprehensive database")
        self.status_label.setStyleSheet("color: #666; font-size: 10px;")
        status_bar_layout.addWidget(self.status_label)
        status_bar_layout.addStretch()

        layout.addWidget(header)
        layout.addWidget(search_frame)
        layout.addWidget(self.scroll_area, 1)
        layout.addWidget(status_bar)

    def load_laws(self):
        """Load all comprehensive laws from the database."""
        self.all_laws = self.db.get_all_comprehensive_laws(limit=300)
        self.filtered_laws = self.all_laws[:]
        self._populate_laws(self.filtered_laws)

    def _filter_laws(self, text):
        """Filter laws based on search text."""
        if not text:
            self.filtered_laws = self.all_laws[:]
        else:
            text_lower = text.lower()
            self.filtered_laws = [
                law for law in self.all_laws
                if text_lower in law['title'].lower() 
                or text_lower in law.get('description', '').lower()
                or text_lower in law.get('category_name', '').lower()
            ]
        self._populate_laws(self.filtered_laws)

    def _populate_laws(self, laws):
        """Populate the scroll area with law cards."""
        # Clear existing cards
        for card in self.card_widgets:
            self.scroll_layout.removeWidget(card)
            card.deleteLater()
        self.card_widgets.clear()

        # Remove empty label if present
        for i in range(self.scroll_layout.count()):
            item = self.scroll_layout.itemAt(i)
            if item and item.widget():
                widget = item.widget()
                if isinstance(widget, QLabel) and ('laws' in widget.text().lower() or 'search' in widget.text().lower()):
                    self.scroll_layout.removeWidget(widget)
                    widget.deleteLater()
                    break

        self.count_label.setText(f"{len(laws)} laws")

        if not laws:
            empty = QLabel("🔍 No laws found matching your search.")
            empty.setAlignment(Qt.AlignCenter)
            empty.setStyleSheet("color: #999; font-size: 14px; padding: 40px;")
            self.scroll_layout.insertWidget(0, empty)
            return

        from gui_news_card import LawCard
        for law in laws:
            card = LawCard(law)
            self.card_widgets.append(card)
            # Insert before the stretch
            self.scroll_layout.insertWidget(self.scroll_layout.count() - 1, card)

        self.status_label.setText(f"Showing {len(laws)} of {len(self.all_laws)} laws")