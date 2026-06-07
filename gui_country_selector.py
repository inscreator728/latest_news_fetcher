from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QScrollArea, QLabel,
                             QFrame, QHBoxLayout, QPushButton, QComboBox,
                             QSizePolicy, QGridLayout)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont
from database import Database
from config import COUNTRY_FEEDS
from rss_fetcher import RSSFetcher


class CountryNewsTab(QWidget):
    """Tab that lets users select a country and view its news."""

    def __init__(self, db, parent=None):
        super().__init__(parent)
        self.db = db
        self.selected_country = "Global (English)"
        self.articles = []
        self.card_widgets = []
        self.is_fetching = False
        self.setup_ui()
        self.load_news()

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

        title_label = QLabel("🌐 World News by Country")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        title_label.setStyleSheet("color: white;")

        # Country selector dropdown
        self.country_combo = QComboBox()
        self.country_combo.setMinimumWidth(220)
        self.country_combo.setStyleSheet("""
            QComboBox {
                padding: 8px 16px;
                border: 2px solid #b0c4de;
                border-radius: 20px;
                font-size: 13px;
                font-weight: bold;
                background-color: white;
                color: #1a1a2e;
                min-height: 20px;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #4a90d9;
                margin-right: 8px;
            }
            QComboBox:hover {
                border: 2px solid #4a90d9;
            }
            QComboBox QAbstractItemView {
                background-color: white;
                selection-background-color: #4a90d9;
                selection-color: white;
                padding: 4px;
            }
        """)
        self.country_combo.addItems(list(COUNTRY_FEEDS.keys()))
        self.country_combo.currentTextChanged.connect(self._on_country_changed)

        self.count_label = QLabel("0 articles")
        self.count_label.setFont(QFont("Segoe UI", 10))
        self.count_label.setStyleSheet("color: #b0c4de; padding-left: 10px;")

        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.country_combo)
        header_layout.addWidget(self.count_label)

        # Quick country buttons row
        quick_frame = QFrame()
        quick_frame.setStyleSheet("QFrame { background-color: #e8edf2; padding: 6px 12px; border-bottom: 1px solid #ddd; }")
        quick_layout = QHBoxLayout(quick_frame)
        quick_layout.setContentsMargins(12, 4, 12, 4)
        quick_layout.setSpacing(6)

        quick_label = QLabel("Quick select:")
        quick_label.setStyleSheet("color: #666; font-size: 10px; font-weight: bold;")

        quick_countries = ["Global (English)", "India", "USA", "United Kingdom", "Japan", "Germany", "UAE / Middle East"]
        for cname in quick_countries:
            btn = QPushButton(cname)
            btn.setFixedHeight(26)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: white;
                    border: 1px solid #ccc;
                    border-radius: 13px;
                    padding: 2px 12px;
                    font-size: 10px;
                    font-weight: bold;
                    color: #333;
                }
                QPushButton:hover {
                    background-color: #4a90d9;
                    color: white;
                    border: 1px solid #4a90d9;
                }
            """)
            btn.clicked.connect(lambda checked, name=cname: self.country_combo.setCurrentText(name))
            quick_layout.addWidget(btn)

        quick_layout.addStretch()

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

        # Status bar
        status_bar = QFrame()
        status_bar.setStyleSheet("QFrame { background-color: #eef1f5; padding: 6px; }")
        status_bar_layout = QHBoxLayout(status_bar)
        status_bar_layout.setContentsMargins(12, 4, 12, 4)
        
        self.fetch_btn = QPushButton("🔄 Fetch News")
        self.fetch_btn.setFixedWidth(120)
        self.fetch_btn.setFixedHeight(28)
        self.fetch_btn.setCursor(Qt.PointingHandCursor)
        self.fetch_btn.setStyleSheet("""
            QPushButton {
                background-color: #4a90d9;
                color: white;
                border: none;
                border-radius: 14px;
                font-size: 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #357abd;
            }
            QPushButton:pressed {
                background-color: #2a5f9e;
            }
        """)
        self.fetch_btn.clicked.connect(self._manual_fetch)

        self.status_label = QLabel("Select a country to view news")
        self.status_label.setStyleSheet("color: #666; font-size: 10px;")
        status_bar_layout.addWidget(self.fetch_btn)
        status_bar_layout.addStretch()
        status_bar_layout.addWidget(self.status_label)

        layout.addWidget(header)
        layout.addWidget(quick_frame)
        layout.addWidget(self.scroll_area, 1)
        layout.addWidget(status_bar)

    def _on_country_changed(self, country_name):
        """Handle country selection change."""
        if not country_name:
            return
        self.selected_country = country_name
        self.load_news()

    def load_news(self):
        """Load news for the selected country."""
        country_name = self.selected_country
        articles = self.db.get_news('world', limit=50, country=country_name)
        
        if articles:
            self.articles = articles
            self._populate_cards(articles)
            self.status_label.setText(f"📰 {len(articles)} articles from {country_name}")
        else:
            # If no articles in DB, fetch them
            self._fetch_country_news()

    def _fetch_country_news(self):
        """Fetch and store news for the selected country."""
        if self.is_fetching:
            return
        self.is_fetching = True
        self.fetch_btn.setEnabled(False)
        self.status_label.setText(f"🔄 Fetching news for {self.selected_country}...")
        
        country_name = self.selected_country
        feeds = COUNTRY_FEEDS.get(country_name, [])
        
        articles = []
        seen_urls = set()
        
        for feed_url in feeds:
            try:
                fetched = RSSFetcher.fetch_single_feed(feed_url)
                for article in fetched:
                    if article['url'] not in seen_urls:
                        seen_urls.add(article['url'])
                        article['country'] = country_name
                        article['category'] = 'world'
                        articles.append(article)
            except Exception:
                continue
        
        if articles:
            count = self.db.insert_news(articles)
            self.articles = self.db.get_news('world', limit=50, country=country_name)
            self._populate_cards(self.articles)
            self.status_label.setText(f"✅ {len(self.articles)} articles from {country_name}")
        else:
            self.status_label.setText(f"⚠️ No articles found for {country_name}")
        
        self.is_fetching = False
        self.fetch_btn.setEnabled(True)

    def _manual_fetch(self):
        """Manual fetch triggered by button."""
        self._fetch_country_news()

    def _populate_cards(self, articles):
        """Populate the scroll area with article cards."""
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
                if isinstance(widget, QLabel):
                    self.scroll_layout.removeWidget(widget)
                    widget.deleteLater()
                    break

        self.count_label.setText(f"{len(articles)} articles")

        if not articles:
            empty = QLabel(f"🌍 No news for {self.selected_country} yet.\nClick 'Fetch News' to get the latest updates!")
            empty.setAlignment(Qt.AlignCenter)
            empty.setStyleSheet("color: #999; font-size: 14px; padding: 40px;")
            self.scroll_layout.insertWidget(0, empty)
            return

        from gui_news_card import NewsCard
        for article in articles:
            card = NewsCard(article)
            self.card_widgets.append(card)
            self.scroll_layout.insertWidget(self.scroll_layout.count() - 1, card)