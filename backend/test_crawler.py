#!/usr/bin/env python3
"""
Test script to verify crawler works
Run with: python test_crawler.py
"""

from app.services.crawler import fetch_categories_from_source, fetch_stories_from_source
import json

def test_categories():
    print("=" * 60)
    print("Testing: Fetch Categories from metruyenchu")
    print("=" * 60)

    categories = fetch_categories_from_source()

    if not categories:
        print("✗ No categories fetched")
        return False

    print(f"\n✓ Successfully fetched {len(categories)} categories\n")

    # Show first 5 categories
    for i, cat in enumerate(categories[:5], 1):
        print(f"{i}. {cat['name']}")
        print(f"   Slug: {cat['slug']}")
        print(f"   URL: {cat['url']}")
        print()

    if len(categories) > 5:
        print(f"... and {len(categories) - 5} more categories")

    return True

def test_stories(category_slug: str = None):
    print("\n" + "=" * 60)
    print("Testing: Fetch Stories from Category")
    print("=" * 60)

    # Get first category if not specified
    if not category_slug:
        categories = fetch_categories_from_source()
        if not categories:
            print("✗ No categories to test stories with")
            return False
        category_slug = categories[0]["slug"]
        print(f"\nUsing category: {categories[0]['name']}")

    stories = fetch_stories_from_source(category_slug)

    if not stories:
        print(f"✗ No stories fetched for category: {category_slug}")
        return False

    print(f"\n✓ Successfully fetched {len(stories)} stories\n")

    # Show first 5 stories
    for i, story in enumerate(stories[:5], 1):
        print(f"{i}. {story['title']}")
        print(f"   URL: {story['url']}")
        print()

    if len(stories) > 5:
        print(f"... and {len(stories) - 5} more stories")

    return True

if __name__ == "__main__":
    test_categories()
    test_stories()

    print("\n" + "=" * 60)
    print("✓ All tests completed!")
    print("=" * 60)
