from gui_base_tab import BaseLawsTab

class BusinessLawsTab(BaseLawsTab):
    """Tab for displaying business laws of India."""
    
    def __init__(self, db, parent=None):
        super().__init__('business_laws', db, parent)
        self.load_laws(category='business_laws')