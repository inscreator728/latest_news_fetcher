from gui_base_tab import BaseNewsTab

class TechNewsTab(BaseNewsTab):
    """Tab for displaying real-time tech news."""
    
    def __init__(self, db, parent=None):
        super().__init__('tech', db, parent)
        self.load_articles()