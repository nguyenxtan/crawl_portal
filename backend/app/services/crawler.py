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

def fetch_stories_from_source(category_url: str, max_pages: int = 5) -> List[Dict]:
    """
    Fetch stories from a category with pagination

    Args:
        category_url: Base URL of category
        max_pages: Maximum pages to crawl (default: 5 for MVP)

    Returns:
        List of dicts with: title, url
    """
    import time

    try:
        logger.info(f"[CRAWL] Starting stories fetch from: {category_url}")
        logger.info(f"[CRAWL] Max pages: {max_pages}")

        stories = []
        seen_urls = set()
        page = 1

        while page <= max_pages:
            # Build paginated URL
            page_url = f"{category_url}?page={page}" if '?' not in category_url else f"{category_url}&page={page}"

            logger.info(f"[CRAWL] Fetching page {page}: {page_url[:60]}...")

            try:
                response = httpx.get(page_url, headers=HEADERS, timeout=15.0, follow_redirects=True)
                response.raise_for_status()
            except httpx.TimeoutException:
                logger.warning(f"[CRAWL] Timeout on page {page}, stopping")
                break
            except httpx.HTTPError as e:
                logger.warning(f"[CRAWL] Error on page {page}: {e}, stopping")
                break

            soup = BeautifulSoup(response.content, 'html.parser')

            # Try multiple selectors for story links
            selectors = [
                'a[href*="/story/"]',
                'a[href*="/truyen/"]',
                '.story-item a',
                '.story a',
                '.book a',
                '.item a[href*="/"]',
                'article a',
            ]

            found_links = []
            for selector in selectors:
                links = soup.select(selector)
                found_links.extend(links)

            if not found_links:
                logger.warning(f"[CRAWL] No story links found on page {page}, stopping")
                break

            logger.debug(f"[CRAWL] Found {len(found_links)} links on page {page}")

            page_stories = 0
            for idx, link in enumerate(found_links, 1):
                href = link.get('href', '').strip()
                title = link.get_text(strip=True)

                # Clean title
                title = clean_text(title)

                # Validate
                if not href or not title or len(title) < 2 or len(title) > 200:
                    logger.debug(f"[SKIP] Invalid: title_len={len(title)}, href_len={len(href)}")
                    continue

                # Skip navigation links
                if any(x in href.lower() for x in ['the-loai', 'category', 'genres', '#', 'javascript:', 'mailto:']):
                    logger.debug(f"[SKIP] Nav link: {href[:40]}")
                    continue

                full_url = urljoin(METRUYENCHU_BASE_URL, href)

                # Check for duplicates
                if full_url in seen_urls:
                    logger.debug(f"[SKIP] Duplicate: {full_url[:50]}")
                    continue

                story = {
                    "title": title,
                    "url": full_url
                }

                seen_urls.add(full_url)
                stories.append(story)
                page_stories += 1
                logger.debug(f"[CRAWL]   {page_stories}. {title[:45]}")

            logger.info(f"[CRAWL] Page {page}: Added {page_stories} stories (total: {len(stories)})")

            # Move to next page
            page += 1

            # Delay between requests (1 second for MVP stability)
            if page <= max_pages:
                time.sleep(1)

        logger.info(f"[CRAWL] ✓ Finished fetching stories. Total: {len(stories)}")
        return stories

    except Exception as e:
        logger.error(f"[CRAWL] ✗ Error fetching stories: {type(e).__name__}: {e}")
        return []
