import httpx
from typing import List, Dict

METRUYENCHU_BASE_URL = "https://metruyenchu.com"

def fetch_categories_from_source() -> List[Dict]:
    try:
        response = httpx.get(f"{METRUYENCHU_BASE_URL}/api/categories", timeout=10.0)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching categories: {e}")
        return []

def fetch_stories_from_source(category_id: int) -> List[Dict]:
    try:
        response = httpx.get(
            f"{METRUYENCHU_BASE_URL}/api/categories/{category_id}/stories",
            timeout=10.0
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching stories for category {category_id}: {e}")
        return []
