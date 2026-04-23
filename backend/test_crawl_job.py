#!/usr/bin/env python3
"""
Test script for crawl job API
Run with: python test_crawl_job.py (requires running server)
"""

import requests
import json
import time

BASE_URL = "http://localhost:8000"

def print_section(title):
    print(f"\n{'='*80}")
    print(f"{title}")
    print(f"{'='*80}\n")

def setup_data():
    """Setup: Create categories, stories, and select some"""
    print_section("SETUP: Preparing Test Data")

    # Fetch categories
    print("1. Fetching categories...")
    response = requests.post(f"{BASE_URL}/api/categories/fetch")
    print(f"   ✓ Response: {response.json()}")

    # Fetch stories
    print("2. Fetching stories for category 1...")
    response = requests.post(
        f"{BASE_URL}/api/stories/fetch",
        json={"category_id": 1, "max_pages": 2}
    )
    result = response.json()
    print(f"   ✓ Response: {result}")

    # Get stories to select some
    print("3. Getting stories from category 1...")
    response = requests.get(f"{BASE_URL}/api/stories/category/1?limit=10")
    stories = response.json()
    print(f"   ✓ Found {len(stories)} stories")

    if stories:
        # Select first 5 stories
        story_ids = [s['id'] for s in stories[:5]]
        print(f"4. Selecting stories {story_ids}...")
        response = requests.post(
            f"{BASE_URL}/api/stories/select",
            json={"story_ids": story_ids}
        )
        print(f"   ✓ Response: {response.json()}")

        return len(story_ids)

    return 0

def test_get_jobs():
    """Test getting list of jobs"""
    print_section("TEST 1: Get All Jobs")

    response = requests.get(f"{BASE_URL}/api/jobs")

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return

    jobs = response.json()
    print(f"✓ Found {len(jobs)} jobs\n")

    if jobs:
        print(f"{'ID':<5} {'Type':<10} {'Status':<10} {'Progress':<12} {'Items':<15}")
        print("-" * 55)
        for job in jobs[-5:]:  # Show last 5 jobs
            items = f"{job['processed_items']}/{job['total_items']}"
            print(f"{job['id']:<5} {job['type']:<10} {job['status']:<10} {job['progress']:.1f}% {items:<15}")

def test_job_stats():
    """Test getting job statistics"""
    print_section("TEST 2: Get Job Statistics")

    response = requests.get(f"{BASE_URL}/api/jobs/stats")

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return

    stats = response.json()
    print("Response:")
    print(json.dumps(stats, indent=2))

def test_start_crawl():
    """Test starting a crawl job"""
    print_section("TEST 3: Start Crawl Job")

    print("Request: POST /api/crawl/start\n")

    response = requests.post(f"{BASE_URL}/api/crawl/start", json={})

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return None

    result = response.json()
    print("Response:")
    print(json.dumps(result, indent=2))

    return result.get('job_id')

def test_get_job_details(job_id):
    """Test getting job details"""
    print_section(f"TEST 4: Get Job Details (ID: {job_id})")

    response = requests.get(f"{BASE_URL}/api/jobs/{job_id}")

    if response.status_code != 200:
        print(f"✗ Failed: {response.status_code}")
        print(response.json())
        return

    job = response.json()
    print("Job Details:")
    print(json.dumps(job, indent=2, default=str))

    print(f"\nSummary:")
    print(f"  Job ID: {job['id']}")
    print(f"  Type: {job['type']}")
    print(f"  Status: {job['status']}")
    print(f"  Progress: {job['progress']:.1f}%")
    print(f"  Processed: {job['processed_items']}/{job['total_items']} stories")
    print(f"  Created: {job['created_at']}")
    print(f"  Updated: {job['updated_at']}")
    if job['completed_at']:
        print(f"  Completed: {job['completed_at']}")

def test_multiple_crawls():
    """Test running multiple crawls"""
    print_section("TEST 5: Run Multiple Crawl Jobs")

    for i in range(2):
        print(f"\nCrawl Run {i+1}:")
        response = requests.post(f"{BASE_URL}/api/crawl/start", json={})

        if response.status_code != 200:
            print(f"  ✗ Failed: {response.status_code}")
            continue

        result = response.json()
        print(f"  ✓ Job ID: {result['job_id']}")
        print(f"    Message: {result['message']}")
        print(f"    Total Stories: {result['total_stories']}")

def test_workflow():
    """Test complete workflow"""
    print_section("COMPLETE WORKFLOW TEST")

    print("1. Get initial jobs...")
    response = requests.get(f"{BASE_URL}/api/jobs")
    initial_count = len(response.json())
    print(f"   Initial job count: {initial_count}")

    print("\n2. Get selection stats...")
    response = requests.get(f"{BASE_URL}/api/stories/selection/count")
    stats = response.json()
    print(f"   Total stories: {stats['total']}")
    print(f"   Selected: {stats['selected']}")
    print(f"   Unselected: {stats['unselected']}")

    if stats['selected'] == 0:
        print("\n   ⚠ No stories selected! Run setup first.")
        return

    print("\n3. Start crawl job...")
    response = requests.post(f"{BASE_URL}/api/crawl/start", json={})
    if response.status_code != 200:
        print(f"   ✗ Failed: {response.status_code}")
        return

    result = response.json()
    job_id = result['job_id']
    print(f"   ✓ Job created: {job_id}")
    print(f"   Message: {result['message']}")

    print("\n4. Check job progress...")
    response = requests.get(f"{BASE_URL}/api/jobs/{job_id}")
    job = response.json()
    print(f"   Status: {job['status']}")
    print(f"   Progress: {job['progress']:.1f}%")
    print(f"   Processed: {job['processed_items']}/{job['total_items']}")

    print("\n5. Final job stats...")
    response = requests.get(f"{BASE_URL}/api/jobs/stats")
    stats = response.json()
    print(json.dumps(stats, indent=2))

if __name__ == "__main__":
    try:
        print("=" * 80)
        print("CRAWL JOB API TEST")
        print("=" * 80)

        # Setup data
        selected_count = setup_data()

        if selected_count > 0:
            # Run tests
            test_get_jobs()
            test_job_stats()
            job_id = test_start_crawl()

            if job_id:
                time.sleep(0.5)  # Wait a moment for DB to update
                test_get_job_details(job_id)

            test_multiple_crawls()
            test_workflow()

        print_section("✓ All tests completed!")
        print("\nAPI Endpoints Summary:")
        print("  POST   /api/crawl/start       - Start crawl job for selected stories")
        print("  GET    /api/jobs              - List all jobs")
        print("  GET    /api/jobs/{id}         - Get specific job details")
        print("  GET    /api/jobs/stats        - Get job statistics")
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
