#!/usr/bin/env python3
"""
Test crawler directly - shows raw crawled data
Run with: python test_crawler.py
"""

from app.services.crawler import fetch_categories_from_source, fetch_stories_from_source
import json
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)-8s | %(name)s | %(message)s'
)

def test_categories():
    print("\n" + "=" * 80)
    print("TEST 1: Fetch Categories from metruyenchu")
    print("=" * 80)

    categories = fetch_categories_from_source()

    if not categories:
        print("✗ FAILED: No categories fetched")
        return False

    print(f"\n✓ SUCCESS: Fetched {len(categories)} categories\n")

    # Show all categories
    print(f"{'#':<3} {'Name':<30} {'Slug':<25} {'URL':<30}")
    print("-" * 90)
    for i, cat in enumerate(categories, 1):
        name = cat['name'][:28]
        slug = cat['slug'][:23]
        url = cat['url'][:28]
        print(f"{i:<3} {name:<30} {slug:<25} {url}...")

    return True

def test_stories(category_slug: str = None):
    print("\n" + "=" * 80)
    print("TEST 2: Fetch Stories from Category")
    print("=" * 80)

    # Get first category if not specified
    if not category_slug:
        print("\n[INFO] Fetching first category...")
        categories = fetch_categories_from_source()
        if not categories:
            print("✗ FAILED: No categories to test stories with")
            return False
        category_slug = categories[0]["slug"]
        print(f"Using category: {categories[0]['name']} ({category_slug})")

    stories = fetch_stories_from_source(category_slug)

    if not stories:
        print(f"⚠ WARNING: No stories fetched for category: {category_slug}")
        print("(This might be because the website structure is different)")
        return True  # Still return True - crawler worked, just no results

    print(f"\n✓ SUCCESS: Fetched {len(stories)} stories\n")

    # Show stories
    print(f"{'#':<3} {'Title':<50} {'URL':<30}")
    print("-" * 85)
    for i, story in enumerate(stories[:20], 1):
        title = story['title'][:48]
        url = story['url'][:28]
        print(f"{i:<3} {title:<50} {url}...")

    if len(stories) > 20:
        print(f"... and {len(stories) - 20} more stories")

    return True

def print_json_example():
    """Print example JSON responses"""
    print("\n" + "=" * 80)
    print("EXAMPLE API RESPONSE: POST /api/categories/fetch")
    print("=" * 80)

    example_response = {
        "status": "success",
        "message": "Fetched and saved 15 categories",
        "count": 15,
        "new_count": 15
    }

    print("\n" + json.dumps(example_response, indent=2))

    print("\n" + "=" * 80)
    print("EXAMPLE API RESPONSE: GET /api/categories")
    print("=" * 80)

    example_categories = [
        {
            "id": 1,
            "name": "Tiên Hiệp",
            "slug": "tien-hiep"
        },
        {
            "id": 2,
            "name": "Kiếm Hiệp",
            "slug": "kiem-hiep"
        },
        {
            "id": 3,
            "name": "Huyền Huyễn",
            "slug": "huyen-huyen"
        }
    ]

    print("\n" + json.dumps(example_categories, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    try:
        success = test_categories()
        if success:
            test_stories()

        print_json_example()

        print("\n" + "=" * 80)
        print("✓ Test completed!")
        print("=" * 80)
        print("\nNext steps:")
        print("1. Run: docker-compose up")
        print("2. Call: curl -X POST http://localhost:8000/api/categories/fetch")
        print("3. Check: curl http://localhost:8000/api/categories")
        print("4. Verify DB: psql -h localhost -U crawl_user -d crawl_truyen")
        print("   SQL: SELECT COUNT(*) FROM categories;")
        print()

    except KeyboardInterrupt:
        print("\n⚠ Test interrupted")
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
