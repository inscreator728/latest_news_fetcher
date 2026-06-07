from gui_base_tab import BaseLawsTab

class NewLawsTab(BaseLawsTab):
    """Tab for displaying new laws of India (current year)."""
    
    def __init__(self, db, parent=None):
        super().__init__('new_laws', db, parent)
        self.load_laws(category='new_laws')