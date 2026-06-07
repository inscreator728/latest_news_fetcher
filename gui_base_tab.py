from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QScrollArea, 
                             QLabel, QFrame, QHBoxLayout, QPushButton)
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont

class BaseNewsTab(QWidget):
    """Base class for all news tabs with common functionality."""

    def __init__(self, category, db, parent=None):
        super().__init__(parent)
        self.category = category
        self.db = db
        self.articles = []
        self.card_widgets = []
        self.setup_ui()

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
        
        title_label = QLabel(self._get_tab_title())
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title_label.setStyleSheet("color: white;")
        
        self.count_label = QLabel("0 articles")
        self.count_label.setFont(QFont("Segoe UI", 10))
        self.count_label.setStyleSheet("color: #b0c4de; padding-left: 10px;")
        
        # Live indicator
        self.live_dot = QLabel("●")
        self.live_dot.setStyleSheet("color: #4CAF50; font-size: 18px; font-weight: bold;")
        self.live_label = QLabel("LIVE")
        self.live_label.setStyleSheet("""
            QLabel {
                color: #4CAF50;
                font-size: 11px;
                font-weight: bold;
                background-color: rgba(76, 175, 80, 0.1);
                padding: 2px 8px;
                border-radius: 10px;
                border: 1px solid #4CAF50;
            }
        """)
        
        header_layout.addWidget(self.live_dot)
        header_layout.addWidget(self.live_label)
        header_layout.addSpacing(10)
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.count_label)

        # Scroll area for articles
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
        self.scroll_layout.setSpacing(8)
        self.scroll_layout.setContentsMargins(12, 12, 12, 12)
        self.scroll_layout.addStretch()

        self.scroll_area.setWidget(self.scroll_content)
        
        # Refresh button
        refresh_btn = QPushButton("🔄 Refresh Now")
        refresh_btn.setFixedWidth(130)
        refresh_btn.setFixedHeight(32)
        refresh_btn.setCursor(Qt.PointingHandCursor)
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #4a90d9;
                color: white;
                border: none;
                border-radius: 16px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #357abd;
            }
            QPushButton:pressed {
                background-color: #2a5f9e;
            }
        """)
        refresh_btn.clicked.connect(self.refresh)

        # Bottom bar
        bottom_bar = QFrame()
        bottom_bar.setStyleSheet("QFrame { background-color: #eef1f5; padding: 6px; }")
        bottom_bar_layout = QHBoxLayout(bottom_bar)
        bottom_bar_layout.setContentsMargins(12, 4, 12, 4)
        self.status_label = QLabel("Ready")
        self.status_label.setStyleSheet("color: #666; font-size: 10px;")
        bottom_bar_layout.addWidget(refresh_btn)
        bottom_bar_layout.addStretch()
        bottom_bar_layout.addWidget(self.status_label)

        layout.addWidget(header)
        layout.addWidget(self.scroll_area, 1)
        layout.addWidget(bottom_bar)

    def _get_tab_title(self):
        titles = {
            'tech': '💻 Tech News',
            'world': '🌍 World News',
            'economics': '📈 Economics',
            'finance_india': '💰 India Finance',
            'new_laws': '⚖️ New Laws of India',
            'business_laws': '🏢 Business Laws',
        }
        return titles.get(self.category, self.category.title())

    def load_articles(self):
        """Load articles from database and populate the UI."""
        articles = self.db.get_news(self.category)
        self._populate_cards(articles)

    def load_laws(self, category=None, year=None):
        """Load laws from database and populate the UI."""
        laws = self.db.get_laws(category=category, year=year)
        self._populate_law_cards(laws)

    def _populate_cards(self, articles):
        """Populate the scroll area with news cards."""
        # Clear existing cards
        self._clear_cards()
        
        self.articles = articles
        self.count_label.setText(f"{len(articles)} articles")
        
        if not articles:
            empty_label = QLabel("No articles yet. Waiting for data...\nThe app will auto-fetch in a moment.")
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setStyleSheet("color: #999; font-size: 14px; padding: 40px;")
            self.scroll_layout.insertWidget(0, empty_label)
            return

        from gui_news_card import NewsCard
        for article in articles:
            card = NewsCard(article)
            self.card_widgets.append(card)
            # Insert before the stretch
            self.scroll_layout.insertWidget(self.scroll_layout.count() - 1, card)

    def _populate_law_cards(self, laws):
        """Populate the scroll area with law cards."""
        self._clear_cards()
        
        self.count_label.setText(f"{len(laws)} laws")
        
        if not laws:
            empty_label = QLabel("No laws found. Fetching data...")
            empty_label.setAlignment(Qt.AlignCenter)
            empty_label.setStyleSheet("color: #999; font-size: 14px; padding: 40px;")
            self.scroll_layout.insertWidget(0, empty_label)
            return

        from gui_news_card import LawCard
        for law in laws:
            card = LawCard(law)
            self.card_widgets.append(card)
            self.scroll_layout.insertWidget(self.scroll_layout.count() - 1, card)

    def _clear_cards(self):
        """Remove all card widgets from the layout."""
        for card in self.card_widgets:
            self.scroll_layout.removeWidget(card)
            card.deleteLater()
        self.card_widgets.clear()
        
        # Remove empty label if present
        for i in range(self.scroll_layout.count()):
            item = self.scroll_layout.itemAt(i)
            if item and item.widget():
                widget = item.widget()
                if isinstance(widget, QLabel) and 'No articles' in widget.text() or 'No laws' in widget.text():
                    self.scroll_layout.removeWidget(widget)
                    widget.deleteLater()
                    break

    def refresh(self):
        """Refresh the articles display from database."""
        self.load_articles()
        self.status_label.setText("🔄 Refreshed")

    def on_new_data(self, category, count):
        """Called when new data is available from the realtime thread."""
        self.status_label.setText(f"✨ {count} new {category} updates!")
        self.refresh()

    def set_status(self, message):
        """Update the status bar message."""
        self.status_label.setText(message[:60])

    def flash_live(self):
        """Flash the LIVE indicator."""
        self.live_dot.setStyleSheet("color: #FF5722; font-size: 18px;")
        QTimer.singleShot(2000, lambda: self.live_dot.setStyleSheet("color: #4CAF50; font-size: 18px;"))


class BaseLawsTab(BaseNewsTab):
    """Base class for law tabs with law-specific loading."""

    def __init__(self, law_type, db, parent=None):
        self.law_type = law_type
        super().__init__(law_type, db, parent)
        self.law_items = []

    def load_articles(self):
        """Override: load laws instead of news."""
        if self.law_type in ('new_laws', 'business_laws'):
            self.load_laws(category=self.law_type)
        else:
            self.load_laws(category=self.law_type)

    def _get_tab_title(self):
        titles = {
            'new_laws': '⚖️ New Laws of India',
            'business_laws': '🏢 Business Laws of India',
        }
        return titles.get(self.law_type, self.law_type.replace('_', ' ').title())

    def on_new_data(self, law_type, count):
        """Called when new law data is available."""
        self.status_label.setText(f"📜 {count} new {law_type} laws added!")
        self.load_laws(category=self.law_type if self.law_type in ('new_laws', 'business_laws') else None)
        self.flash_live()