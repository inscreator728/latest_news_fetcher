import feedparser
import requests
import re
from datetime import datetime
from bs4 import BeautifulSoup
from config import RSS_FEEDS

class RSSFetcher:
    """Fetches and parses RSS feeds for news articles."""

    @staticmethod
    def _extract_image(entry):
        """Extract image URL from various RSS feed formats."""
        # Check multiple possible locations for images
        if hasattr(entry, 'media_content') and entry.media_content:
            for media in entry.media_content:
                if 'url' in media:
                    return media['url']
        
        if hasattr(entry, 'media_thumbnail') and entry.media_thumbnail:
            for thumb in entry.media_thumbnail:
                if 'url' in thumb:
                    return thumb['url']
        
        # Check enclosures
        if hasattr(entry, 'enclosures') and entry.enclosures:
            for enc in entry.enclosures:
                if hasattr(enc, 'type') and 'image' in enc.type:
                    return enc.href
        
        # Try to extract from content HTML
        content_html = ''
        if hasattr(entry, 'content') and entry.content:
            content_html = entry.content[0].get('value', '')
        elif hasattr(entry, 'summary'):
            content_html = entry.summary
        
        if content_html:
            soup = BeautifulSoup(content_html, 'html.parser')
            img = soup.find('img')
            if img and img.get('src'):
                return img.get('src')
        
        # Try media:content namespace
        if hasattr(entry, 'media_content'):
            return entry.media_content

        # Fallback: search for image URL in description
        if hasattr(entry, 'summary'):
            url_match = re.search(r'https?://[^\s"\'<>]+\.(?:jpg|jpeg|png|gif|webp)', entry.summary)
            if url_match:
                return url_match.group(0)
        
        return None

    @staticmethod
    def _parse_date(entry):
        """Parse published date from feed entry."""
        if hasattr(entry, 'published_parsed') and entry.published_parsed:
            try:
                return datetime(*entry.published_parsed[:6]).isoformat()
            except:
                pass
        if hasattr(entry, 'published'):
            # Try common date formats
            for fmt in [
                '%a, %d %b %Y %H:%M:%S %z',
                '%a, %d %b %Y %H:%M:%S %Z',
                '%Y-%m-%dT%H:%M:%S%z',
                '%Y-%m-%dT%H:%M:%SZ',
                '%Y-%m-%d %H:%M:%S',
            ]:
                try:
                    return datetime.strptime(entry.published, fmt).isoformat()
                except:
                    pass
        return datetime.now().isoformat()

    @classmethod
    def fetch_category(cls, category):
        """Fetch all feeds for a given category and return deduplicated articles."""
        feeds = RSS_FEEDS.get(category, [])
        if not feeds:
            return []
        
        articles = []
        seen_urls = set()
        
        for feed_url in feeds:
            try:
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                }
                response = requests.get(feed_url, headers=headers, timeout=15)
                response.raise_for_status()
                
                parsed = feedparser.parse(response.content)
                
                for entry in parsed.entries:
                    url = entry.get('link', '')
                    if not url or url in seen_urls:
                        continue
                    seen_urls.add(url)
                    
                    image_url = cls._extract_image(entry)
                    
                    # Determine source name from feed
                    source = getattr(parsed.feed, 'title', feed_url.split('/')[2]) if hasattr(parsed, 'feed') else feed_url.split('/')[2]
                    
                    # Get description
                    description = entry.get('summary', '')
                    if description:
                        # Clean HTML tags
                        soup = BeautifulSoup(description, 'html.parser')
                        description = soup.get_text(strip=True)[:500]
                    
                    articles.append({
                        'title': entry.get('title', 'Untitled'),
                        'description': description,
                        'content': entry.get('summary', ''),
                        'url': url,
                        'image_url': image_url or '',
                        'source': source,
                        'category': category,
                        'published_at': cls._parse_date(entry),
                    })
                    
            except Exception as e:
                print(f"Error fetching {feed_url}: {e}")
                continue
        
        return articles

    @classmethod
    def fetch_single_feed(cls, feed_url):
        """Fetch a single RSS feed URL and return articles."""
        articles = []
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(feed_url, headers=headers, timeout=15)
            response.raise_for_status()
            
            parsed = feedparser.parse(response.content)
            source = getattr(parsed.feed, 'title', feed_url.split('/')[2]) if hasattr(parsed, 'feed') else feed_url.split('/')[2]
            
            for entry in parsed.entries:
                url = entry.get('link', '')
                if not url:
                    continue
                
                image_url = cls._extract_image(entry)
                description = entry.get('summary', '')
                if description:
                    soup = BeautifulSoup(description, 'html.parser')
                    description = soup.get_text(strip=True)[:500]
                
                articles.append({
                    'title': entry.get('title', 'Untitled'),
                    'description': description,
                    'content': entry.get('summary', ''),
                    'url': url,
                    'image_url': image_url or '',
                    'source': source,
                    'category': 'world',
                    'published_at': cls._parse_date(entry),
                })
        except Exception as e:
            print(f"Error fetching feed {feed_url}: {e}")
        
        return articles

    @classmethod
    def fetch_tech(cls):
        return cls.fetch_category('tech')

    @classmethod
    def fetch_world(cls):
        return cls.fetch_category('world')

    @classmethod
    def fetch_economics(cls):
        return cls.fetch_category('economics')

    @classmethod
    def fetch_finance_india(cls):
        return cls.fetch_category('finance_india')

    @classmethod
    def fetch_all_news(cls):
        """Fetch all news categories in one call."""
        all_news = []
        for category in ['tech', 'world', 'economics', 'finance_india']:
            try:
                articles = cls.fetch_category(category)
                all_news.extend(articles)
            except Exception as e:
                print(f"Error fetching {category}: {e}")
        return all_news