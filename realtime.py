from PyQt5.QtCore import QThread, pyqtSignal
from database import Database
from rss_fetcher import RSSFetcher
from law_scraper import LawScraper
from config import POLL_INTERVALS, LAW_CATEGORIES

class NewsPollingThread(QThread):
    """Background thread that polls RSS feeds for new news articles."""
    new_data_available = pyqtSignal(str, int)  # category, count of new items
    status_message = pyqtSignal(str)

    def __init__(self, category, interval=None):
        super().__init__()
        self.category = category
        self.interval = interval or POLL_INTERVALS["news"]
        self.running = True
        self.db = Database()

    def run(self):
        while self.running:
            try:
                self.status_message.emit(f"Fetching {self.category} news...")
                articles = RSSFetcher.fetch_category(self.category)
                
                if articles:
                    count = self.db.insert_news(articles)
                    if count > 0:
                        self.new_data_available.emit(self.category, count)
                        self.status_message.emit(f"✓ {count} new {self.category} articles added")
                    else:
                        self.status_message.emit(f"No new {self.category} articles")
                else:
                    self.status_message.emit(f"No articles fetched for {self.category}")
                    
            except Exception as e:
                self.status_message.emit(f"Error fetching {self.category}: {str(e)[:50]}")
            
            # Sleep for the interval
            for _ in range(self.interval):
                if not self.running:
                    break
                self.msleep(1000)  # sleep 1 second at a time for responsive shutdown

    def stop(self):
        self.running = False
        self.wait(5000)


class LawsPollingThread(QThread):
    """Background thread that scrapes law data."""
    new_laws_available = pyqtSignal(str, int)  # category, count
    status_message = pyqtSignal(str)

    def __init__(self, law_type, interval=None):
        super().__init__()
        self.law_type = law_type  # 'new_laws', 'business_laws', or a specific category key
        self.interval = interval or POLL_INTERVALS["laws"]
        self.running = True
        self.db = Database()

    def run(self):
        while self.running:
            try:
                self.status_message.emit(f"Fetching {self.law_type} laws...")
                
                if self.law_type == 'new_laws':
                    laws = LawScraper.fetch_new_laws()
                elif self.law_type == 'business_laws':
                    laws = LawScraper.fetch_business_laws()
                elif self.law_type in LAW_CATEGORIES:
                    laws = LawScraper.fetch_laws_by_category(self.law_type, LAW_CATEGORIES[self.law_type])
                else:
                    laws = []
                
                if laws:
                    count = self.db.insert_law(laws)
                    if count > 0:
                        self.new_laws_available.emit(self.law_type, count)
                        self.status_message.emit(f"✓ {count} new {self.law_type} laws added")
                    else:
                        self.status_message.emit(f"No new {self.law_type} laws")
                else:
                    self.status_message.emit(f"No laws fetched for {self.law_type}")
                    
            except Exception as e:
                self.status_message.emit(f"Error fetching {self.law_type} laws: {str(e)[:50]}")
            
            for _ in range(self.interval):
                if not self.running:
                    break
                self.msleep(1000)

    def stop(self):
        self.running = False
        self.wait(5000)


class AllLawsPollingThread(QThread):
    """Background thread that scrapes laws for ALL categories."""
    new_laws_available = pyqtSignal(str, int)  # category, count
    status_message = pyqtSignal(str)

    def __init__(self, interval=None):
        super().__init__()
        self.interval = interval or (POLL_INTERVALS["laws"] * 2)  # longer interval for all categories
        self.running = True
        self.db = Database()

    def run(self):
        while self.running:
            try:
                self.status_message.emit("Fetching all law categories...")
                
                for cat_key, cat_name in LAW_CATEGORIES.items():
                    if not self.running:
                        break
                    try:
                        laws = LawScraper.fetch_laws_by_category(cat_key, cat_name)
                        if laws:
                            count = self.db.insert_law(laws)
                            if count > 0:
                                self.new_laws_available.emit(cat_key, count)
                    except:
                        continue
                
                self.status_message.emit("✓ All law categories updated")
                    
            except Exception as e:
                self.status_message.emit(f"Error fetching laws: {str(e)[:50]}")
            
            for _ in range(self.interval):
                if not self.running:
                    break
                self.msleep(1000)

    def stop(self):
        self.running = False
        self.wait(5000)


class RealtimeManager:
    """Manages all polling threads for the application."""

    def __init__(self):
        self.threads = {}

    def start_news_thread(self, category, callback):
        """Start a news polling thread for a given category."""
        thread = NewsPollingThread(category)
        thread.new_data_available.connect(callback)
        thread.start()
        self.threads[f"news_{category}"] = thread
        return thread

    def start_laws_thread(self, law_type, callback):
        """Start a laws polling thread."""
        thread = LawsPollingThread(law_type)
        thread.new_laws_available.connect(callback)
        thread.start()
        self.threads[f"laws_{law_type}"] = thread
        return thread

    def start_all_laws_thread(self, callback):
        """Start thread for all law categories."""
        thread = AllLawsPollingThread()
        thread.new_laws_available.connect(callback)
        thread.start()
        self.threads["all_laws"] = thread
        return thread

    def stop_all(self):
        """Stop all polling threads."""
        for name, thread in self.threads.items():
            thread.stop()
        self.threads.clear()