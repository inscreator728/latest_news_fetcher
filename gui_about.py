from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QFrame,
                             QHBoxLayout, QPushButton, QSizePolicy)
from PyQt5.QtCore import Qt, QUrl
from PyQt5.QtGui import QFont, QPixmap, QDesktopServices, QColor
from config import APP_INFO
import os

class AboutTab(QWidget):
    """About tab showing company info, founder details, and social links."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(40, 30, 40, 30)
        layout.setSpacing(20)
        layout.setAlignment(Qt.AlignCenter)

        # Scroll wrapper
        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setSpacing(20)
        scroll_layout.setAlignment(Qt.AlignCenter)

        # ===== LOGO SECTION =====
        logo_frame = QFrame()
        logo_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0f0c29, stop:0.5 #1a1a2e, stop:1 #4a90d9);
                border-radius: 20px;
                padding: 30px;
                max-width: 500px;
            }
        """)
        logo_layout = QVBoxLayout(logo_frame)
        logo_layout.setAlignment(Qt.AlignCenter)

        # Try to load the logo image
        logo_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lrd.jpg")
        logo_label = QLabel()
        logo_label.setAlignment(Qt.AlignCenter)
        logo_label.setFixedSize(160, 160)
        
        if os.path.exists(logo_path):
            pixmap = QPixmap(logo_path)
            if not pixmap.isNull():
                scaled = pixmap.scaled(160, 160, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                # Make it circular
                from PyQt5.QtGui import QPainterPath, QRegion
                logo_label.setPixmap(scaled)
                # Create circular mask
                from PyQt5.QtWidgets import QGraphicsOpacityEffect
                logo_label.setStyleSheet("""
                    QLabel {
                        border: 4px solid #FFD700;
                        border-radius: 80px;
                        background-color: transparent;
                    }
                """)
            else:
                logo_label.setText("📡")
                logo_label.setStyleSheet("font-size: 72px; color: white;")
        else:
            logo_label.setText("📡")
            logo_label.setStyleSheet("font-size: 72px; color: white;")
        
        logo_label.setFixedSize(160, 160)

        app_name = QLabel(APP_INFO["name"])
        app_name.setFont(QFont("Segoe UI", 24, QFont.Bold))
        app_name.setStyleSheet("color: white;")
        app_name.setAlignment(Qt.AlignCenter)

        app_tagline = QLabel("Real-time News · Finance · Indian Laws")
        app_tagline.setFont(QFont("Segoe UI", 12))
        app_tagline.setStyleSheet("color: #b0c4de;")
        app_tagline.setAlignment(Qt.AlignCenter)

        version_label = QLabel(f"Version {APP_INFO['version']}")
        version_label.setFont(QFont("Segoe UI", 10))
        version_label.setStyleSheet("color: #FFD700; font-weight: bold; background-color: rgba(255,215,0,0.15); padding: 4px 16px; border-radius: 12px; border: 1px solid #FFD700;")

        logo_layout.addWidget(logo_label, 0, Qt.AlignCenter)
        logo_layout.addSpacing(12)
        logo_layout.addWidget(app_name)
        logo_layout.addWidget(app_tagline)
        logo_layout.addSpacing(6)
        logo_layout.addWidget(version_label, 0, Qt.AlignCenter)

        # ===== COMPANY INFO =====
        info_frame = QFrame()
        info_frame.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border: 2px solid #e0e0e0;
                border-radius: 16px;
                padding: 24px;
            }
        """)
        info_layout = QVBoxLayout(info_frame)
        info_layout.setSpacing(12)

        info_title = QLabel("🏢 Company Information")
        info_title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        info_title.setStyleSheet("color: #1a1a2e;")

        # Company details
        company_label = QLabel(f"Company:  {APP_INFO['company']}")
        company_label.setFont(QFont("Segoe UI", 13, QFont.Bold))
        company_label.setStyleSheet("color: #333;")

        founder_label = QLabel(f"Founder:  {APP_INFO['founder']}")
        founder_label.setFont(QFont("Segoe UI", 13))
        founder_label.setStyleSheet("color: #555;")

        desc_label = QLabel(APP_INFO["description"])
        desc_label.setWordWrap(True)
        desc_label.setFont(QFont("Segoe UI", 11))
        desc_label.setStyleSheet("color: #666; line-height: 1.5;")

        info_layout.addWidget(info_title)
        info_layout.addWidget(company_label)
        info_layout.addWidget(founder_label)
        info_layout.addWidget(desc_label)

        # ===== SOCIAL LINKS =====
        social_frame = QFrame()
        social_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9ff;
                border: 2px solid #d0d7de;
                border-radius: 16px;
                padding: 24px;
            }
        """)
        social_layout = QVBoxLayout(social_frame)
        social_layout.setSpacing(12)

        social_title = QLabel("🌐 Connect With Us")
        social_title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        social_title.setStyleSheet("color: #1a1a2e;")

        # Telegram
        telegram_frame = QFrame()
        telegram_frame.setStyleSheet("QFrame { background-color: #e8f4fd; border-radius: 12px; padding: 8px; }")
        telegram_layout = QHBoxLayout(telegram_frame)

        telegram_icon = QLabel("✈️")
        telegram_icon.setStyleSheet("font-size: 24px;")
        telegram_label = QLabel("Telegram: @lrd_soul")
        telegram_label.setFont(QFont("Segoe UI", 13, QFont.Bold))
        telegram_label.setStyleSheet("color: #0088cc;")
        
        telegram_btn = QPushButton("Open Telegram")
        telegram_btn.setCursor(Qt.PointingHandCursor)
        telegram_btn.setStyleSheet("""
            QPushButton {
                background-color: #0088cc;
                color: white;
                border: none;
                border-radius: 16px;
                padding: 6px 18px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #006699;
            }
        """)
        telegram_btn.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("https://t.me/lrd_soul")))
        
        telegram_layout.addWidget(telegram_icon)
        telegram_layout.addWidget(telegram_label)
        telegram_layout.addStretch()
        telegram_layout.addWidget(telegram_btn)

        # Instagram
        instagram_frame = QFrame()
        instagram_frame.setStyleSheet("QFrame { background-color: #fce4ec; border-radius: 12px; padding: 8px; }")
        instagram_layout = QHBoxLayout(instagram_frame)

        instagram_icon = QLabel("📷")
        instagram_icon.setStyleSheet("font-size: 24px;")
        instagram_label = QLabel("Instagram: @lrd_soul")
        instagram_label.setFont(QFont("Segoe UI", 13, QFont.Bold))
        instagram_label.setStyleSheet("color: #e1306c;")
        
        instagram_btn = QPushButton("Open Instagram")
        instagram_btn.setCursor(Qt.PointingHandCursor)
        instagram_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #f09433, stop:0.3 #e6683c, stop:0.7 #dc2743, stop:1 #cc2366);
                color: white;
                border: none;
                border-radius: 16px;
                padding: 6px 18px;
                font-size: 11px;
                font-weight: bold;
            }
            QPushButton:hover {
                opacity: 0.9;
            }
        """)
        instagram_btn.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("https://instagram.com/lrd_soul")))
        
        instagram_layout.addWidget(instagram_icon)
        instagram_layout.addWidget(instagram_label)
        instagram_layout.addStretch()
        instagram_layout.addWidget(instagram_btn)

        social_layout.addWidget(social_title)
        social_layout.addWidget(telegram_frame)
        social_layout.addWidget(instagram_frame)

        # ===== FEATURES SECTION =====
        features_frame = QFrame()
        features_frame.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border: 2px solid #e0e0e0;
                border-radius: 16px;
                padding: 24px;
            }
        """)
        features_layout = QVBoxLayout(features_frame)
        features_layout.setSpacing(8)

        features_title = QLabel("✨ Features")
        features_title.setFont(QFont("Segoe UI", 16, QFont.Bold))
        features_title.setStyleSheet("color: #1a1a2e;")

        features = [
            "💻 Real-time Tech News from HackerNews, TechCrunch, The Verge & more",
            "🌍 World News & Economics with Country Selector (20+ countries)",
            "💰 Indian Finance Updates (Economic Times, Moneycontrol, LiveMint)",
            "⚖️ New Laws of India & Business Laws (real-time scraping)",
            "📚 Complete List of All Indian Laws (75+ laws with descriptions)",
            "📖 All Law Categories with clickable category dialogs",
            "🖼️ Images loaded asynchronously in every news card",
            "🔄 Auto-refresh every 45 seconds (news) / 2 minutes (laws)",
            "🗄️ Local SQLite database stores everything for offline access",
            "🔍 Search functionality across all Indian laws",
            "🌐 Multi-country news support with quick-select buttons",
        ]

        for feature in features:
            f_label = QLabel(feature)
            f_label.setFont(QFont("Segoe UI", 11))
            f_label.setStyleSheet("color: #555; padding: 2px 0;")
            features_layout.addWidget(f_label)

        # Assemble all into scroll layout
        scroll_layout.addWidget(logo_frame)
        scroll_layout.addWidget(info_frame)
        scroll_layout.addWidget(social_frame)
        scroll_layout.addWidget(features_frame)
        scroll_layout.addStretch()

        # Main scroll area
        from PyQt5.QtWidgets import QScrollArea
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setWidget(scroll_content)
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

        layout.addWidget(scroll)