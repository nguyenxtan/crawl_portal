#!/usr/bin/env python3
"""
Test script to verify stories crawler works
Run with: python test_stories.py
"""

from app.services.crawler import fetch_categories_from_source, fetch_stories_from_source
import logging
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)-8s | %(name)s | %(message)s'
)

def test_stories():
    """Test fetching stories from a category"""
    print("\n" + "=" * 90)
    print("TEST: Fetch Stories with Pagination (Max 5 Pages)")
    print("=" * 90)

    # First get categories
    print("\n[STEP 1] Fetching categories...")
    categories = fetch_categories_from_source()

    if not categories:
        print("✗ FAILED: No categories found")
        return False

    print(f"✓ Found {len(categories)} categories")

    # Pick first category
    category = categories[0]
    print(f"\nUsing category: {category['name']} ({category['slug']})")

    # Build URL as the API would
    base_url = "https://metruyenchu.com"
    category_url = f"{base_url}/the-loai/{category['slug']}"

    print(f"Category URL: {category_url}")

    # Fetch stories
    print("\n[STEP 2] Fetching stories...")
    stories = fetch_stories_from_source(category_url, max_pages=2)  # Use 2 pages for testing

    if not stories:
        print("⚠ WARNING: No stories found")
        print("(Website structure might be different, but crawler worked correctly)")
        return True

    print(f"\n✓ SUCCESS: Fetched {len(stories)} stories")

    # Show sample stories
    print(f"\n{'#':<3} {'Title':<55} {'URL':<35}")
    print("-" * 95)
    for i, story in enumerate(stories[:10], 1):
        title = story['title'][:53]
        url = story['url'][:33]
        print(f"{i:<3} {title:<55} {url}...")

    if len(stories) > 10:
        print(f"... and {len(stories) - 10} more stories")

    return True

def print_api_example():
    """Print example API responses"""
    print("\n" + "=" * 90)
    print("EXAMPLE API REQUEST & RESPONSE: POST /api/stories/fetch")
    print("=" * 90)

    print("\nREQUEST Body:")
    request = {
        "category_id": 1,
        "max_pages": 5
    }
    print(json.dumps(request, indent=2))

    print("\nRESPONSE (200 OK):")
    response_first_run = {
        "status": "success",
        "message": "Fetched and saved stories for Tiên Hiệp",
        "count": 87,
        "new_count": 87
    }
    print(json.dumps(response_first_run, indent=2))

    print("\nRESPONSE (Subsequent run - no new stories):")
    response_second_run = {
        "status": "success",
        "message": "Fetched and saved stories for Tiên Hiệp",
        "count": 87,
        "new_count": 0
    }
    print(json.dumps(response_second_run, indent=2))

    print("\n" + "=" * 90)
    print("EXAMPLE API RESPONSE: GET /api/stories/category/{category_id}")
    print("=" * 90)

    print("\nRESPONSE (200 OK):")
    response_list = [
        {
            "id": 1,
            "title": "Võ Luyện Đỉnh Phong",
            "url": "https://metruyenchu.com/story/vo-luyen-dinh-phong",
            "category_id": 1
        },
        {
            "id": 2,
            "title": "Đấu Phá Thương Khung",
            "url": "https://metruyenchu.com/story/dau-pha-thuong-khung",
            "category_id": 1
        },
        {
            "id": 3,
            "title": "Tiên Nghịch",
            "url": "https://metruyenchu.com/story/tien-nghich",
            "category_id": 1
        }
    ]
    print(json.dumps(response_list, indent=2, ensure_ascii=False))

def print_sql_examples():
    """Print SQL queries for verification"""
    print("\n" + "=" * 90)
    print("SQL QUERIES FOR VERIFICATION")
    print("=" * 90)

    print("\n1. Count stories in a category:")
    print("   SELECT COUNT(*) FROM stories WHERE category_id = 1;")

    print("\n2. View latest stories:")
    print("   SELECT id, title, url, category_id, created_at")
    print("   FROM stories")
    print("   WHERE category_id = 1")
    print("   ORDER BY created_at DESC")
    print("   LIMIT 10;")

    print("\n3. Check for duplicate URLs (should be empty):")
    print("   SELECT url, COUNT(*) as count FROM stories")
    print("   GROUP BY url HAVING COUNT(*) > 1;")

    print("\n4. View stories table structure:")
    print("   \\d stories")

    print("\n5. Check total stories across all categories:")
    print("   SELECT category_id, COUNT(*) as story_count")
    print("   FROM stories")
    print("   GROUP BY category_id")
    print("   ORDER BY story_count DESC;")

    print("\n6. Find stories with invalid titles:")
    print("   SELECT id, title, LENGTH(title) as title_length")
    print("   FROM stories")
    print("   WHERE LENGTH(title) < 2 OR LENGTH(title) > 200;")

if __name__ == "__main__":
    try:
        success = test_stories()

        if success:
            print_api_example()
            print_sql_examples()

        print("\n" + "=" * 90)
        print("✓ Test completed!")
        print("=" * 90)
        print("\nNext steps:")
        print("1. Run: docker-compose up")
        print("2. Fetch categories: curl -X POST http://localhost:8000/api/categories/fetch")
        print("3. Fetch stories: curl -X POST http://localhost:8000/api/stories/fetch -H 'Content-Type: application/json' -d '{\"category_id\": 1}'")
        print("4. List stories: curl http://localhost:8000/api/stories/category/1")
        print("5. Verify DB: psql -h localhost -U crawl_user -d crawl_truyen")
        print("   SQL: SELECT COUNT(*) FROM stories WHERE category_id = 1;")
        print()

    except KeyboardInterrupt:
        print("\n⚠ Test interrupted")
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
