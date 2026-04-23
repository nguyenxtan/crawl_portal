import httpx
import re
from typing import List, Dict
from bs4 import BeautifulSoup
from urllib.parse import urljoin

METRUYENCHU_BASE_URL = "https://metruyenchu.com"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

def fetch_categories_from_source() -> List[Dict]:
    try:
        url = f"{METRUYENCHU_BASE_URL}/"
        response = httpx.get(url, headers=HEADERS, timeout=15.0, follow_redirects=True)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        categories = []

        # Look for category links - adjust selector based on actual site structure
        category_links = soup.select('a[href*="/the-loai/"], a[href*="/category/"]')

        for link in category_links:
            href = link.get('href', '')
            text = link.get_text(strip=True)

            if not href or not text or len(text) < 2:
                continue

            # Create slug from URL
            slug = re.sub(r'[^a-z0-9-]', '', href.lower()).strip('/')
            if not slug:
                slug = re.sub(r'[^a-z0-9-]', '-', text.lower())

            category = {
                "id": slug,
                "name": text,
                "slug": slug,
                "url": urljoin(METRUYENCHU_BASE_URL, href)
            }

            # Avoid duplicates
            if not any(c["slug"] == category["slug"] for c in categories):
                categories.append(category)

        print(f"✓ Fetched {len(categories)} categories from metruyenchu")
        return categories

    except httpx.TimeoutException:
        print("✗ Timeout fetching categories")
        return []
    except Exception as e:
        print(f"✗ Error fetching categories: {e}")
        return []

def fetch_stories_from_source(category_slug: str) -> List[Dict]:
    try:
        # First, fetch categories to get the category URL
        categories = fetch_categories_from_source()
        category_url = next((c["url"] for c in categories if c["slug"] == category_slug), None)

        if not category_url:
            print(f"Category {category_slug} not found")
            return []

        response = httpx.get(category_url, headers=HEADERS, timeout=15.0, follow_redirects=True)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
        stories = []

        # Look for story links - adjust selector based on actual site structure
        story_links = soup.select('a[href*="/story/"], a[href*="/truyen/"], .story-item a')

        for link in story_links[:100]:  # Limit to first 100 stories
            href = link.get('href', '')
            title = link.get_text(strip=True)

            if not href or not title or len(title) < 2:
                continue

            # Skip if it's a category link
            if any(x in href.lower() for x in ['the-loai', 'category', 'genres']):
                continue

            story = {
                "id": re.sub(r'[^a-z0-9-]', '', href.lower()),
                "title": title,
                "url": urljoin(METRUYENCHU_BASE_URL, href)
            }

            if story["id"] and not any(s["url"] == story["url"] for s in stories):
                stories.append(story)

        print(f"✓ Fetched {len(stories)} stories from category {category_slug}")
        return stories

    except Exception as e:
        print(f"✗ Error fetching stories for category {category_slug}: {e}")
        return []
