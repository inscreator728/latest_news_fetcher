from PyQt5.QtWidgets import (QFrame, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QSizePolicy, QWidget)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QByteArray
from PyQt5.QtGui import QPixmap, QFont, QDesktopServices, QPalette, QColor
from PyQt5.QtCore import QUrl
import requests
from datetime import datetime

class ImageLoader(QThread):
    """Background thread to load images without blocking UI."""
    image_loaded = pyqtSignal(QByteArray)

    def __init__(self, url):
        super().__init__()
        self.url = url

    def run(self):
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(self.url, headers=headers, timeout=10)
            if response.status_code == 200:
                self.image_loaded.emit(QByteArray(response.content))
        except:
            pass


class NewsCard(QFrame):
    """A card widget to display a news article with image, title, description."""

    def __init__(self, article_data, parent=None):
        super().__init__(parent)
        self.article_data = article_data
        self.image_loader = None
        self.setup_ui()

    def setup_ui(self):
        self.setFrameShape(QFrame.StyledPanel)
        self.setFrameShadow(QFrame.Raised)
        self.setStyleSheet("""
            NewsCard {
                background-color: #ffffff;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                margin: 4px;
            }
            NewsCard:hover {
                border: 1px solid #4a90d9;
                background-color: #f8f9ff;
            }
        """)
        
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(12, 10, 12, 10)
        main_layout.setSpacing(12)

        # Image section (left side)
        self.image_label = QLabel()
        self.image_label.setFixedSize(120, 90)
        self.image_label.setAlignment(Qt.AlignCenter)
        self.image_label.setStyleSheet("""
            QLabel {
                background-color: #f0f0f0;
                border-radius: 6px;
                border: 1px solid #ddd;
            }
        """)
        self.image_label.setScaledContents(True)
        
        # Set placeholder
        placeholder = QPixmap(120, 90)
        placeholder.fill(QColor("#e0e0e0"))
        self.image_label.setPixmap(placeholder)

        # Text section (right side)
        text_layout = QVBoxLayout()
        text_layout.setSpacing(4)

        # Source & Time row
        source_time_layout = QHBoxLayout()
        
        # Source badge
        source_label = QLabel(f"📰 {self.article_data.get('source', 'Unknown')}")
        source_label.setStyleSheet("""
            QLabel {
                color: #4a90d9;
                font-size: 11px;
                font-weight: bold;
                background-color: #e8f0fe;
                padding: 2px 8px;
                border-radius: 10px;
            }
        """)
        
        # Time
        time_str = self._format_time(self.article_data.get('published_at', ''))
        time_label = QLabel(f"🕐 {time_str}")
        time_label.setStyleSheet("color: #888; font-size: 10px;")
        
        source_time_layout.addWidget(source_label)
        source_time_layout.addStretch()
        source_time_layout.addWidget(time_label)

        # Title
        title_label = QLabel(self.article_data.get('title', 'No Title'))
        title_label.setWordWrap(True)
        title_label.setFont(QFont("Segoe UI", 11, QFont.Bold))
        title_label.setStyleSheet("color: #1a1a2e;")
        title_label.setMaximumHeight(50)
        title_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        # Description
        desc = self.article_data.get('description', '')
        if len(desc) > 150:
            desc = desc[:147] + "..."
        desc_label = QLabel(desc)
        desc_label.setWordWrap(True)
        desc_label.setFont(QFont("Segoe UI", 9))
        desc_label.setStyleSheet("color: #555;")
        desc_label.setMaximumHeight(40)

        # Read More button
        read_more_btn = QPushButton("🔗 Read More")
        read_more_btn.setFixedWidth(120)
        read_more_btn.setFixedHeight(28)
        read_more_btn.setCursor(Qt.PointingHandCursor)
        read_more_btn.setStyleSheet("""
            QPushButton {
                background-color: #4a90d9;
                color: white;
                border: none;
                border-radius: 14px;
                font-size: 11px;
                font-weight: bold;
                padding: 4px 12px;
            }
            QPushButton:hover {
                background-color: #357abd;
            }
            QPushButton:pressed {
                background-color: #2a5f9e;
            }
        """)
        read_more_btn.clicked.connect(self._open_url)

        text_layout.addLayout(source_time_layout)
        text_layout.addWidget(title_label)
        text_layout.addWidget(desc_label)
        text_layout.addStretch()
        text_layout.addWidget(read_more_btn, alignment=Qt.AlignLeft)

        main_layout.addWidget(self.image_label)
        main_layout.addLayout(text_layout, 1)

        # Load image in background
        self._load_image()

    def _load_image(self):
        image_url = self.article_data.get('image_url', '')
        if image_url:
            self.image_loader = ImageLoader(image_url)
            self.image_loader.image_loaded.connect(self._set_image)
            self.image_loader.start()

    def _set_image(self, data):
        pixmap = QPixmap()
        if pixmap.loadFromData(data):
            scaled = pixmap.scaled(120, 90, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            self.image_label.setPixmap(scaled)

    def _open_url(self):
        url = self.article_data.get('url', '')
        if url:
            QDesktopServices.openUrl(QUrl(url))

    def _format_time(self, time_str):
        if not time_str:
            return "Just now"
        try:
            # Try parsing ISO format
            if 'T' in time_str:
                dt = datetime.fromisoformat(time_str.replace('Z', '+00:00').split('+')[0])
            else:
                dt = datetime.strptime(time_str[:19], '%Y-%m-%d %H:%M:%S')
            
            now = datetime.now()
            diff = now - dt
            
            if diff.days > 7:
                return dt.strftime('%b %d')
            elif diff.days > 0:
                return f"{diff.days}d ago"
            elif diff.seconds >= 3600:
                return f"{diff.seconds // 3600}h ago"
            elif diff.seconds >= 60:
                return f"{diff.seconds // 60}m ago"
            else:
                return "Just now"
        except:
            return time_str[:10] if len(time_str) > 10 else time_str

    def closeEvent(self, event):
        if self.image_loader and self.image_loader.isRunning():
            self.image_loader.quit()
            self.image_loader.wait(1000)
        super().closeEvent(event)


class LawCard(QFrame):
    """A card widget to display a law item."""

    def __init__(self, law_data, parent=None):
        super().__init__(parent)
        self.law_data = law_data
        self.setup_ui()

    def setup_ui(self):
        self.setFrameShape(QFrame.StyledPanel)
        self.setFrameShadow(QFrame.Raised)
        self.setStyleSheet("""
            LawCard {
                background-color: #fafbfc;
                border: 1px solid #d0d7de;
                border-radius: 8px;
                margin: 4px;
                border-left: 4px solid #4a90d9;
            }
            LawCard:hover {
                background-color: #f0f4ff;
                border-left: 4px solid #2a5f9e;
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 12, 16, 12)
        layout.setSpacing(6)

        # Top row: Category badge + Date
        top_layout = QHBoxLayout()
        
        cat_name = self.law_data.get('category_name', self.law_data.get('category', 'General'))
        cat_badge = QLabel(f"⚖️ {cat_name}")
        cat_badge.setStyleSheet("""
            QLabel {
                color: #4a90d9;
                font-size: 10px;
                font-weight: bold;
                background-color: #e8f0fe;
                padding: 2px 10px;
                border-radius: 10px;
            }
        """)
        
        date_label = QLabel(f"📅 {self.law_data.get('date_enacted', 'N/A')}")
        date_label.setStyleSheet("color: #888; font-size: 10px;")
        
        top_layout.addWidget(cat_badge)
        top_layout.addStretch()
        top_layout.addWidget(date_label)

        # Source
        source_label = QLabel(f"🏛️ {self.law_data.get('source', 'India Code')}")
        source_label.setStyleSheet("color: #666; font-size: 10px; font-style: italic;")

        # Title
        title_label = QLabel(self.law_data.get('title', 'No Title'))
        title_label.setWordWrap(True)
        title_label.setFont(QFont("Segoe UI", 11, QFont.Bold))
        title_label.setStyleSheet("color: #1a1a2e;")

        # Description
        desc = self.law_data.get('description', '')
        if desc:
            if len(desc) > 200:
                desc = desc[:197] + "..."
            desc_label = QLabel(desc)
            desc_label.setWordWrap(True)
            desc_label.setStyleSheet("color: #555; font-size: 9px;")

        # Year badge
        year_label = QLabel(f"Year: {self.law_data.get('year', 'N/A')}")
        year_label.setStyleSheet("""
            QLabel {
                color: #8b6914;
                font-size: 10px;
                font-weight: bold;
                background-color: #fff8e1;
                padding: 2px 8px;
                border-radius: 10px;
                max-width: 80px;
            }
        """)

        # Read More button
        read_more_btn = QPushButton("🔗 View Full Law")
        read_more_btn.setFixedWidth(130)
        read_more_btn.setFixedHeight(28)
        read_more_btn.setCursor(Qt.PointingHandCursor)
        read_more_btn.setStyleSheet("""
            QPushButton {
                background-color: #2d8659;
                color: white;
                border: none;
                border-radius: 14px;
                font-size: 10px;
                font-weight: bold;
                padding: 4px 12px;
            }
            QPushButton:hover {
                background-color: #236b47;
            }
        """)
        read_more_btn.clicked.connect(self._open_url)

        layout.addLayout(top_layout)
        layout.addWidget(source_label)
        layout.addWidget(title_label)
        if desc:
            layout.addWidget(desc_label)
        bottom_layout = QHBoxLayout()
        bottom_layout.addWidget(year_label)
        bottom_layout.addStretch()
        bottom_layout.addWidget(read_more_btn)
        layout.addLayout(bottom_layout)

    def _open_url(self):
        url = self.law_data.get('url', '')
        if url:
            QDesktopServices.openUrl(QUrl(url))