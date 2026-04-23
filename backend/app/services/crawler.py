import httpx
import re
import logging
from typing import List, Dict, Optional
from bs4 import BeautifulSoup
from urllib.parse import urljoin

logger = logging.getLogger(__name__)

METRUYENCHU_BASE_URL = "https://metruyenchu.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

def clean_text(text: str) -> str:
    """Clean category/story name: remove extra whitespace and special chars"""
    if not text:
        return ""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())
    # Remove leading/trailing special characters
    text = re.sub(r'^[\W_]+|[\W_]+$', '', text)
    return text

def create_slug(text: str) -> str:
    """Create URL-friendly slug from text"""
    # Convert to lowercase and replace spaces with hyphens
    slug = text.lower()
    slug = re.sub(r'[^\w\s-]', '', slug)
    slug = re.sub(r'[-\s]+', '-', slug)
    slug = slug.strip('-')
    return slug

def is_valid_category_name(name: str) -> bool:
    """Validate category name"""
    if not name or len(name) < 2 or len(name) > 100:
        return False
    # Reject if too many numbers or special chars
    if len(re.findall(r'\d', name)) / len(name) > 0.5:
        return False
    return True

def fetch_categories_from_source() -> List[Dict]:
    """
    Fetch categories from metruyenchu
    Returns list of dicts with: id, name, slug, url
    """
    try:
        logger.info(f"[CRAWL] Starting category fetch from {METRUYENCHU_BASE_URL}")
        url = f"{METRUYENCHU_BASE_URL}/"

        response = httpx.get(url, headers=HEADERS, timeout=15.0, follow_redirects=True)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        categories = []
        seen_slugs = set()

        # Try multiple selectors for better coverage
        selectors = [
            'a[href*="/the-loai/"]',           # Vietnamese: /the-loai/
            'a[href*="/category/"]',
            'a[href*="/genres/"]',
            '.category a',
            '.categories a',
            'nav a[href*="/"]',
        ]

        found_links = []
        for selector in selectors:
            links = soup.select(selector)
            found_links.extend(links)
            if links:
                logger.debug(f"[CRAWL] Found {len(links)} links with selector: {selector}")

        logger.info(f"[CRAWL] Total links found: {len(found_links)}")

        for idx, link in enumerate(found_links, 1):
            href = link.get('href', '').strip()
            text = link.get_text(strip=True)

            # Clean the text
            text = clean_text(text)

            # Validate
            if not href or not is_valid_category_name(text):
                logger.debug(f"[SKIP] Invalid: href={href[:50]}, name={text}")
                continue

            # Skip category links in navigation
            if any(x in href.lower() for x in ['#', 'javascript:', 'mailto:']):
                logger.debug(f"[SKIP] Invalid link type: {href[:50]}")
                continue

            # Create slug
            slug = create_slug(text)

            if not slug:
                logger.debug(f"[SKIP] Could not create slug for: {text}")
                continue

            # Check for duplicates
            if slug in seen_slugs:
                logger.debug(f"[SKIP] Duplicate slug: {slug}")
                continue

            category = {
                "id": slug,
                "name": text,
                "slug": slug,
                "url": urljoin(METRUYENCHU_BASE_URL, href)
            }

            seen_slugs.add(slug)
            categories.append(category)
            logger.info(f"[CRAWL] {idx}. {text} → {slug}")

        logger.info(f"[CRAWL] ✓ Successfully fetched {len(categories)} categories")
        return categories

    except httpx.TimeoutException as e:
        logger.error(f"[CRAWL] ✗ Timeout (15s) fetching categories: {e}")
        return []
    except httpx.ConnectError as e:
        logger.error(f"[CRAWL] ✗ Connection error: {e}")
        return []
    except Exception as e:
        logger.error(f"[CRAWL] ✗ Error fetching categories: {type(e).__name__}: {e}")
        return []

def fetch_stories_from_source(category_slug: str) -> List[Dict]:
    """
    Fetch stories from a category
    Returns list of dicts with: id, title, url
    """
    try:
        logger.info(f"[CRAWL] Starting stories fetch for category: {category_slug}")

        # First, fetch categories to get the category URL
        categories = fetch_categories_from_source()
        category_url = next(
            (c["url"] for c in categories if c["slug"] == category_slug),
            None
        )

        if not category_url:
            logger.error(f"[CRAWL] ✗ Category not found: {category_slug}")
            return []

        logger.info(f"[CRAWL] Fetching from URL: {category_url}")
        response = httpx.get(category_url, headers=HEADERS, timeout=15.0, follow_redirects=True)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        stories = []
        seen_urls = set()

        # Try multiple selectors for story links
        selectors = [
            'a[href*="/story/"]',
            'a[href*="/truyen/"]',
            '.story-item a',
            '.story a',
            '.book a',
            'article a',
        ]

        found_links = []
        for selector in selectors:
            links = soup.select(selector)
            found_links.extend(links)

        logger.info(f"[CRAWL] Total story links found: {len(found_links)}")

        for idx, link in enumerate(found_links[:100], 1):  # Limit to 100
            href = link.get('href', '').strip()
            title = link.get_text(strip=True)

            # Clean title
            title = clean_text(title)

            # Validate
            if not href or not title or len(title) < 2 or len(title) > 200:
                logger.debug(f"[SKIP] Invalid story: href={href[:30]}, title={title[:30]}")
                continue

            # Skip category links
            if any(x in href.lower() for x in ['the-loai', 'category', 'genres', '#']):
                logger.debug(f"[SKIP] Category link: {href[:50]}")
                continue

            full_url = urljoin(METRUYENCHU_BASE_URL, href)

            # Check for duplicates
            if full_url in seen_urls:
                logger.debug(f"[SKIP] Duplicate URL: {full_url[:50]}")
                continue

            story = {
                "id": create_slug(title),
                "title": title,
                "url": full_url
            }

            seen_urls.add(full_url)
            stories.append(story)
            logger.debug(f"[CRAWL] {idx}. {title[:50]}")

        logger.info(f"[CRAWL] ✓ Fetched {len(stories)} stories from {category_slug}")
        return stories

    except Exception as e:
        logger.error(f"[CRAWL] ✗ Error fetching stories for {category_slug}: {e}")
        return []
