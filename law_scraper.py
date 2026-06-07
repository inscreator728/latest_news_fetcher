import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime
from config import LAW_CATEGORIES, CURRENT_YEAR

class LawScraper:
    """Scrapes Indian laws from various government sources."""

    @staticmethod
    def _get_headers():
        return {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }

    @classmethod
    def _scrape_indiacode(cls, category_key, category_name):
        """Scrape laws from India Code website for current year."""
        articles = []
        try:
            url = f"https://www.indiacode.nic.in/handle/123456789/{CURRENT_YEAR}/recent-submissions"
            response = requests.get(url, headers=cls._get_headers(), timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                items = soup.select('.item-list .item, .list-item, tr')
                
                for item in items[:30]:
                    try:
                        title_el = item.select_one('a, .title, h3, h4')
                        desc_el = item.select_one('.description, p, .abstract, .text-muted')
                        
                        if not title_el:
                            continue
                        
                        title = title_el.get_text(strip=True)
                        link = title_el.get('href', '')
                        if link and not link.startswith('http'):
                            link = f"https://www.indiacode.nic.in{link}"
                        
                        description = desc_el.get_text(strip=True)[:500] if desc_el else f"{category_name} - Law enacted in India"
                        
                        if title and len(title) > 10:
                            articles.append({
                                'title': title,
                                'description': description,
                                'category': category_key,
                                'category_name': category_name,
                                'date_enacted': datetime.now().strftime('%Y-%m-%d'),
                                'url': link,
                                'source': 'India Code',
                                'year': CURRENT_YEAR,
                            })
                    except:
                        continue
        except Exception as e:
            print(f"Error scraping India Code for {category_name}: {e}")
        return articles

    @classmethod
    def _scrape_prs_india(cls):
        """Scrape bill/law information from PRS India."""
        articles = []
        try:
            response = requests.get('https://prsindia.org/billtrack', headers=cls._get_headers(), timeout=15)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, 'html.parser')
                items = soup.select('table tbody tr, .views-row, .bill-item')
                
                for item in items[:40]:
                    try:
                        cells = item.select('td, .field-content')
                        if len(cells) >= 2:
                            title_el = cells[0].select_one('a') if cells else None
                            if not title_el:
                                continue
                            title = title_el.get_text(strip=True)
                            link = title_el.get('href', '')
                            if link and not link.startswith('http'):
                                link = f"https://prsindia.org{link}"
                            description = cells[1].get_text(strip=True)[:300] if len(cells) > 1 else ''
                            
                            # Try to determine category from title/description
                            category = cls._categorize_law(title + ' ' + description)
                            
                            articles.append({
                                'title': title,
                                'description': description,
                                'category': category,
                                'category_name': LAW_CATEGORIES.get(category, category),
                                'date_enacted': datetime.now().strftime('%Y-%m-%d'),
                                'url': link,
                                'source': 'PRS India',
                                'year': CURRENT_YEAR,
                            })
                    except:
                        continue
        except Exception as e:
            print(f"Error scraping PRS India: {e}")
        return articles

    @classmethod
    def _scrape_legal_news(cls):
        """Scrape legal news from Indian legal news sources."""
        articles = []
        sources = [
            ('https://www.barandbench.com/rss/news', 'Bar & Bench'),
            ('https://www.livelaw.in/feed', 'LiveLaw'),
            ('https://www.legallyindia.com/feed', 'Legally India'),
        ]
        
        for feed_url, source_name in sources:
            try:
                response = requests.get(feed_url, headers=cls._get_headers(), timeout=10)
                if response.status_code == 200:
                    import feedparser
                    parsed = feedparser.parse(response.content)
                    
                    for entry in parsed.entries[:15]:
                        title = entry.get('title', '')
                        description = entry.get('summary', '')
                        if description:
                            soup = BeautifulSoup(description, 'html.parser')
                            description = soup.get_text(strip=True)[:500]
                        
                        category = cls._categorize_law(title + ' ' + description)
                        
                        articles.append({
                            'title': title,
                            'description': description,
                            'category': category,
                            'category_name': LAW_CATEGORIES.get(category, category),
                            'date_enacted': datetime.now().strftime('%Y-%m-%d'),
                            'url': entry.get('link', ''),
                            'source': source_name,
                            'year': CURRENT_YEAR,
                        })
            except Exception as e:
                print(f"Error scraping {source_name}: {e}")
                continue
        
        return articles

    @staticmethod
    def _categorize_law(text):
        """Categorize a law based on keywords in its title/description."""
        text_lower = text.lower()
        
        categories = {
            'constitutional': ['constitution', 'fundamental rights', 'supreme court', 'constitutional'],
            'criminal': ['criminal', 'penal code', 'ipc', 'crime', 'criminal procedure', 'bail', 'arrest', 'prison'],
            'civil': ['civil', 'code of civil procedure', 'cpc', 'civil procedure', 'tort'],
            'corporate': ['company', 'corporate', 'llp', 'insolvency', 'bankruptcy', 'sebi', 'securities', 'merger', 'acquisition'],
            'taxation': ['tax', 'gst', 'income tax', 'goods and services tax', 'customs', 'excise'],
            'labour': ['labour', 'employee', 'workplace', 'wage', 'industrial', 'trade union', 'provident fund'],
            'property': ['property', 'real estate', 'land', 'rent', 'tenancy', 'registration'],
            'family': ['marriage', 'divorce', 'family', 'succession', 'inheritance', 'adoption', 'guardian'],
            'environment': ['environment', 'forest', 'wildlife', 'pollution', 'climate', 'green'],
            'consumer': ['consumer', 'goods', 'service', 'consumer protection', 'product liability'],
            'intellectual_property': ['patent', 'copyright', 'trademark', 'intellectual property', 'design'],
            'banking': ['banking', 'rbi', 'reserve bank', 'insurance', 'financial', 'loan', 'credit'],
            'education': ['education', 'university', 'school', 'student', 'teacher', 'college'],
            'health': ['health', 'medical', 'hospital', 'drug', 'pharma', 'clinical', 'disease'],
            'cyber': ['cyber', 'information technology', 'data protection', 'digital', 'electronic', 'privacy'],
        }
        
        max_score = 0
        best_category = 'corporate'  # default
        
        for cat_key, keywords in categories.items():
            score = sum(1 for kw in keywords if kw in text_lower)
            if score > max_score:
                max_score = score
                best_category = cat_key
        
        return best_category

    @classmethod
    def fetch_new_laws(cls):
        """Fetch new laws of India (current year)."""
        articles = []
        # Get from all categories that have 'new' laws
        for cat_key, cat_name in LAW_CATEGORIES.items():
            try:
                items = cls._scrape_indiacode(cat_key, cat_name)
                articles.extend(items)
            except:
                continue
        
        # Also fetch from PRS India
        try:
            prs_items = cls._scrape_prs_india()
            articles.extend(prs_items)
        except:
            pass
        
        # Filter for current year
        current_year_articles = [a for a in articles if a.get('year') == CURRENT_YEAR]
        return current_year_articles if current_year_articles else articles

    @classmethod
    def fetch_business_laws(cls):
        """Fetch business/corporate laws of India."""
        articles = []
        # Fetch corporate category laws
        try:
            items = cls._scrape_indiacode('corporate', 'Corporate & Business Laws')
            articles.extend(items)
        except:
            pass
        
        # Also fetch taxation laws (important for business)
        try:
            items = cls._scrape_indiacode('taxation', 'Taxation Laws')
            articles.extend(items)
        except:
            pass
        
        # Get legal news about business laws
        try:
            news_items = cls._scrape_legal_news()
            business_items = [n for n in news_items if n.get('category') in ('corporate', 'taxation', 'banking')]
            articles.extend(business_items)
        except:
            pass
        
        return articles

    @classmethod
    def fetch_laws_by_category(cls, category_key, category_name=None):
        """Fetch laws for a specific category."""
        articles = []
        
        # Try India Code
        try:
            items = cls._scrape_indiacode(category_key, category_name or LAW_CATEGORIES.get(category_key, category_key))
            articles.extend(items)
        except:
            pass
        
        # Get legal news for this category
        try:
            news_items = cls._scrape_legal_news()
            filtered = [n for n in news_items if n.get('category') == category_key]
            articles.extend(filtered)
        except:
            pass
        
        return articles

    @classmethod
    def fetch_all_category_laws(cls):
        """Fetch laws for all categories."""
        all_laws = []
        for cat_key, cat_name in LAW_CATEGORIES.items():
            try:
                items = cls.fetch_laws_by_category(cat_key, cat_name)
                all_laws.extend(items)
            except:
                continue
        return all_laws