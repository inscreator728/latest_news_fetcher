from PyQt5.QtWidgets import QTabWidget
from gui_base_tab import BaseNewsTab

class WorldNewsTab(BaseNewsTab):
    """Tab for displaying real-time world news."""
    
    def __init__(self, db, parent=None):
        super().__init__('world', db, parent)
        self.load_articles()

class EconomicsTab(BaseNewsTab):
    """Tab for displaying real-time economics news."""
    
    def __init__(self, db, parent=None):
        super().__init__('economics', db, parent)
        self.load_articles()

class WorldEconomicsTab(QTabWidget):
    """Combined tab with World News and Economics as sub-tabs."""
    
    def __init__(self, db, realtime_manager, parent=None):
        super().__init__(parent)
        self.db = db
        self.realtime_manager = realtime_manager
        
        # Create sub-tabs
        self.world_tab = WorldNewsTab(db, self)
        self.econ_tab = EconomicsTab(db, self)
        
        self.addTab(self.world_tab, "🌍 World News")
        self.addTab(self.econ_tab, "📈 Economics")
        
        self.setStyleSheet("""
            QTabWidget::pane {
                border: none;
                background-color: #f5f5f5;
            }
            QTabBar::tab {
                background: #e0e0e0;
                padding: 10px 24px;
                font-size: 12px;
                font-weight: bold;
                color: #555;
                border: none;
                border-top-left-radius: 6px;
                border-top-right-radius: 6px;
                margin-right: 2px;
            }
            QTabBar::tab:selected {
                background: #4a90d9;
                color: white;
            }
            QTabBar::tab:hover:!selected {
                background: #d0d0d0;
            }
        """)
        
        # Start realtime threads
        self.realtime_manager.start_news_thread('world', self.world_tab.on_new_data)
        self.realtime_manager.start_news_thread('economics', self.econ_tab.on_new_data)