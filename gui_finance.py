from gui_base_tab import BaseNewsTab

class IndiaFinanceTab(BaseNewsTab):
    """Tab for displaying real-time Indian finance/market news."""
    
    def __init__(self, db, parent=None):
        super().__init__('finance_india', db, parent)
        self.load_articles()