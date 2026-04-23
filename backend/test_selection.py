#!/usr/bin/env python3
"""
Test script for story selection API
Run with: python test_selection.py (requires running server)
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def print_section(title):
    print(f"\n{'='*80}")
    print(f"{title}")
    print(f"{'='*80}\n")

def test_get_stories_by_category():
    """Test getting stories from a category"""
    print_section("TEST 1: Get Stories from Category 1")

    response = requests.get(f"{BASE_URL}/api/stories/category/1?limit=10")

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return None

    stories = response.json()
    print(f"✓ Found {len(stories)} stories\n")

    if stories:
        print(f"{'ID':<5} {'Title':<50} {'Selected':<10}")
        print("-" * 65)
        for story in stories[:5]:
            title = story['title'][:48]
            selected = "Yes" if story.get('is_selected', False) else "No"
            print(f"{story['id']:<5} {title:<50} {selected:<10}")

    return stories

def test_select_stories(story_ids):
    """Test selecting stories"""
    print_section(f"TEST 2: Select Stories (IDs: {story_ids})")

    payload = {"story_ids": story_ids}
    print(f"Request: POST /api/stories/select")
    print(f"Body: {json.dumps(payload, indent=2)}\n")

    response = requests.post(
        f"{BASE_URL}/api/stories/select",
        json=payload
    )

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return False

    result = response.json()
    print(f"Response:")
    print(json.dumps(result, indent=2))
    return True

def test_get_selected_stories():
    """Test getting only selected stories"""
    print_section("TEST 3: Get Selected Stories Only")

    response = requests.get(f"{BASE_URL}/api/stories/?selected=true&limit=10")

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return None

    stories = response.json()
    print(f"✓ Found {len(stories)} selected stories\n")

    if stories:
        print(f"{'ID':<5} {'Title':<50} {'Category':<10}")
        print("-" * 65)
        for story in stories:
            title = story['title'][:48]
            print(f"{story['id']:<5} {title:<50} {story['category_id']:<10}")
    else:
        print("No stories selected yet")

    return stories

def test_get_unselected_stories():
    """Test getting only unselected stories"""
    print_section("TEST 4: Get Unselected Stories Only")

    response = requests.get(f"{BASE_URL}/api/stories/?selected=false&limit=10")

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return None

    stories = response.json()
    print(f"✓ Found {len(stories)} unselected stories")

    return stories

def test_selection_stats():
    """Test getting selection statistics"""
    print_section("TEST 5: Get Selection Statistics")

    response = requests.get(f"{BASE_URL}/api/stories/selection/count")

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return False

    stats = response.json()
    print(f"Response:")
    print(json.dumps(stats, indent=2))
    return True

def test_selection_stats_by_category(category_id):
    """Test getting selection statistics for a category"""
    print_section(f"TEST 6: Get Selection Stats for Category {category_id}")

    response = requests.get(f"{BASE_URL}/api/stories/selection/count?category_id={category_id}")

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return False

    stats = response.json()
    print(f"Response:")
    print(json.dumps(stats, indent=2))
    return True

def test_deselect_stories(story_ids):
    """Test deselecting stories"""
    print_section(f"TEST 7: Deselect Stories (IDs: {story_ids})")

    payload = {"story_ids": story_ids}
    response = requests.post(
        f"{BASE_URL}/api/stories/deselect",
        json=payload
    )

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return False

    result = response.json()
    print(f"Response:")
    print(json.dumps(result, indent=2))
    return True

def test_clear_selection():
    """Test clearing all selections"""
    print_section("TEST 8: Clear All Selections")

    response = requests.post(f"{BASE_URL}/api/stories/clear-selection")

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return False

    result = response.json()
    print(f"Response:")
    print(json.dumps(result, indent=2))
    return True

if __name__ == "__main__":
    try:
        print("=" * 80)
        print("STORY SELECTION API TEST")
        print("=" * 80)

        # Get initial stories
        stories = test_get_stories_by_category()
        if not stories:
            print("\n✗ No stories found. Make sure to:")
            print("  1. Run: docker-compose up")
            print("  2. Fetch categories: curl -X POST http://localhost:8000/api/categories/fetch")
            print("  3. Fetch stories: curl -X POST http://localhost:8000/api/stories/fetch -H 'Content-Type: application/json' -d '{\"category_id\": 1}'")
            exit(1)

        # Select first 5 stories
        story_ids = [s['id'] for s in stories[:5]]
        if test_select_stories(story_ids):
            # Get selected stories
            test_get_selected_stories()

            # Get unselected stories
            test_get_unselected_stories()

            # Get stats overall
            test_selection_stats()

            # Get stats for category
            if stories:
                test_selection_stats_by_category(stories[0]['category_id'])

            # Deselect some
            if len(story_ids) > 2:
                test_deselect_stories(story_ids[:2])

            # Check stats again
            test_selection_stats()

            # Clear all selections
            test_clear_selection()

            # Final stats
            test_selection_stats()

        print_section("✓ All tests completed!")
        print("\nAPI Summary:")
        print("  POST   /api/stories/select          - Select stories by ID list")
        print("  POST   /api/stories/deselect        - Deselect stories by ID list")
        print("  POST   /api/stories/clear-selection - Clear all selections")
        print("  GET    /api/stories?selected=true   - Get only selected stories")
        print("  GET    /api/stories?selected=false  - Get only unselected stories")
        print("  GET    /api/stories/selection/count - Get selection statistics")
        print()

    except requests.exceptions.ConnectionError:
        print("\n✗ Connection failed. Make sure the backend is running:")
        print("   docker-compose up backend")
    except KeyboardInterrupt:
        print("\n\n⚠ Test interrupted")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
