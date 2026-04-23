# Stories Backend Implementation

## Overview

Implemented complete Stories feature with:
- ✓ Pagination support (max 5 pages for MVP)
- ✓ Data cleaning & duplicate detection
- ✓ Comprehensive logging
- ✓ 1-second delay between page requests
- ✓ Unique URL constraint in database

---

## Database Schema

### Stories Table

```sql
CREATE TABLE stories (
    id SERIAL PRIMARY KEY,
    category_id INTEGER NOT NULL REFERENCES categories(id),
    title VARCHAR NOT NULL,
    url VARCHAR NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_category_id (category_id),
    INDEX idx_created_at (created_at),
    INDEX idx_category_created (category_id, created_at)
);
```

**Constraints:**
- ✓ `url` - UNIQUE (prevents duplicate stories)
- ✓ `category_id` - FOREIGN KEY (references categories.id)
- ✓ `title` - NOT NULL (required field)
- ✓ `url` - NOT NULL & UNIQUE (required and unique)

---

## API Endpoints

### 1. Fetch Stories for Category

**Endpoint:** `POST /api/stories/fetch`

**Request:**
```bash
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{
    "category_id": 1,
    "max_pages": 5
  }'
```

**Request Body:**
```json
{
  "category_id": 1,
  "max_pages": 5
}
```

**Parameters:**
- `category_id` (required): Integer - Category ID to crawl
- `max_pages` (optional): Integer - Max pages to crawl (default: 5)

**Response (First Run - 87 New Stories):**
```json
{
  "status": "success",
  "message": "Fetched and saved stories for Tiên Hiệp",
  "count": 87,
  "new_count": 87
}
```

**Response (Subsequent Run - No New Stories):**
```json
{
  "status": "success",
  "message": "Fetched and saved stories for Tiên Hiệp",
  "count": 87,
  "new_count": 0
}
```

**Response (No Stories Found):**
```json
{
  "status": "success",
  "message": "No stories found for category Tiên Hiệp",
  "count": 0,
  "new_count": 0
}
```

**Error Response (Category Not Found):**
```json
{
  "detail": "Category 999 not found"
}
```

---

### 2. Get Stories by Category

**Endpoint:** `GET /api/stories/category/{category_id}`

**Request:**
```bash
curl "http://localhost:8000/api/stories/category/1?skip=0&limit=100"
```

**Query Parameters:**
- `skip` (optional): Integer - Number of stories to skip (default: 0)
- `limit` (optional): Integer - Number of stories to return (default: 100)

**Response:**
```json
[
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
```

---

### 3. Get Single Story

**Endpoint:** `GET /api/stories/{story_id}`

**Request:**
```bash
curl http://localhost:8000/api/stories/1
```

**Response:**
```json
{
  "id": 1,
  "title": "Võ Luyện Đỉnh Phong",
  "url": "https://metruyenchu.com/story/vo-luyen-dinh-phong",
  "category_id": 1
}
```

**Error Response (Not Found):**
```json
{
  "detail": "Story not found"
}
```

---

## Crawler Implementation

### How It Works

1. **Get Category** - Fetch category from database to get slug
2. **Build URL** - Construct category URL: `https://metruyenchu.com/the-loai/{slug}`
3. **Paginate** - Fetch pages with `?page=1`, `?page=2`, etc.
4. **Max Pages** - Stop after max_pages (default: 5 for MVP)
5. **Parse** - Extract story title and URL from HTML
6. **Clean** - Remove duplicates, invalid links, trim titles
7. **Save** - Insert into database, skip if URL exists

### Example Crawl Flow

```
Category: Tiên Hiệp (slug: tien-hiep)
Category URL: https://metruyenchu.com/the-loai/tien-hiep

Page 1: ?page=1
  - Found 20 stories
  - Saved 20 new stories
  - [Wait 1 second]

Page 2: ?page=2
  - Found 20 stories
  - Saved 20 new stories
  - [Wait 1 second]

Page 3: ?page=3
  - Found 20 stories
  - Saved 20 new stories
  - [Wait 1 second]

Page 4: ?page=4
  - Found 15 stories
  - Saved 15 new stories
  - [Wait 1 second]

Page 5: ?page=5
  - Found 12 stories
  - Saved 12 new stories
  - [Stop - reached max_pages]

Total: 87 stories fetched and saved
```

---

## Data Cleaning

### Story Title Cleaning

| Input | Cleaned | Reason |
|-------|---------|--------|
| "  Võ Luyện Đỉnh Phong  " | "Võ Luyện Đỉnh Phong" | Trim whitespace |
| "Đấu Phá Thương Khung!!!" | "Đấu Phá Thương Khung" | Remove special chars |
| "Tiên Nghịch   " | "Tiên Nghịch" | Trim trailing spaces |

### Validation

- ✓ Title length: 2-200 characters
- ✓ URL must be valid HTTP(S) link
- ✓ Skip navigation/category links (contain: `/the-loai/`, `/category/`, etc.)
- ✓ Skip JavaScript links (`javascript:void(0)`)

### Duplicate Detection

- ✓ Check URL uniqueness before insert
- ✓ Database constraint: UNIQUE on URL column
- ✓ In-memory set tracking for per-crawl deduplication

---

## Logging

### Log Prefixes

- `[CRAWL]` - Web scraping operations
- `[API]` - API endpoint operations
- `[DB]` - Database operations
- `[SKIP]` - Skipped items

### Example Log Output

```
INFO     | crawler  | [CRAWL] Starting stories fetch from: https://metruyenchu.com/the-loai/tien-hiep
INFO     | crawler  | [CRAWL] Max pages: 5
INFO     | crawler  | [CRAWL] Fetching page 1: https://metruyenchu.com/the-loai/tien-hiep?page=1...
DEBUG    | crawler  | [CRAWL] Found 25 links on page 1
INFO     | crawler  | [CRAWL]   1. Võ Luyện Đỉnh Phong
INFO     | crawler  | [CRAWL]   2. Đấu Phá Thương Khung
INFO     | crawler  | [CRAWL]   3. Tiên Nghịch
DEBUG    | crawler  | [SKIP] Nav link: /the-loai/kiem-hiep
DEBUG    | crawler  | [SKIP] Duplicate: https://metruyenchu.com/story/vo-luyen-dinh-phong
INFO     | crawler  | [CRAWL] Page 1: Added 20 stories (total: 20)
INFO     | crawler  | [CRAWL] Fetching page 2: https://metruyenchu.com/the-loai/tien-hiep?page=2...
...
INFO     | crawler  | [CRAWL] ✓ Finished fetching stories. Total: 87
INFO     | stories  | [API] Crawled 87 stories, now saving to DB...
DEBUG    | stories  | [DB] New story: Võ Luyện Đỉnh Phong
DEBUG    | stories  | [DB] New story: Đấu Phá Thương Khung
...
INFO     | stories  | [API] ✓ Saved 87 new stories to database
```

---

## Database Verification

### Connect to PostgreSQL

```bash
docker exec -it crawl_truyen_postgres psql -U crawl_user -d crawl_truyen
```

### Count Stories in Category

```sql
SELECT COUNT(*) as story_count
FROM stories
WHERE category_id = 1;
```

**Output:**
```
 story_count
-----------
          87
(1 row)
```

### List Stories with Pagination

```sql
SELECT id, title, url, created_at
FROM stories
WHERE category_id = 1
ORDER BY created_at DESC
LIMIT 10;
```

**Output:**
```
 id |              title              |                        url                        |         created_at
----+---------------------------------+----------------------------------------------------+----------------------------
  1 | Võ Luyện Đỉnh Phong              | https://metruyenchu.com/story/vo-luyen-dinh-phong | 2024-04-23 10:45:30.123456
  2 | Đấu Phá Thương Khung             | https://metruyenchu.com/story/dau-pha-thuong-khung | 2024-04-23 10:45:31.234567
  3 | Tiên Nghịch                      | https://metruyenchu.com/story/tien-nghich         | 2024-04-23 10:45:32.345678
...
```

### Check for Duplicates (Should Be Empty)

```sql
SELECT url, COUNT(*) as count
FROM stories
GROUP BY url
HAVING COUNT(*) > 1;
```

**Output:** (empty - no duplicates)
```
 url | count
-----+-------
(0 rows)
```

### Stories per Category

```sql
SELECT c.id, c.name, COUNT(s.id) as story_count
FROM categories c
LEFT JOIN stories s ON c.id = s.category_id
GROUP BY c.id, c.name
ORDER BY story_count DESC;
```

**Output:**
```
 id |      name      | story_count
----+----------------+-------------
  1 | Tiên Hiệp      |          87
  2 | Kiếm Hiệp      |          64
  3 | Huyền Huyễn    |          52
  4 | Linh Dị        |          45
  5 | Ngôn Tình      |          38
```

---

## Performance

### Rate Limiting

- **1 second delay between page requests** for stability
- Prevents overwhelming target website
- Allows time for HTML parsing between requests
- Typical crawl time: 5-10 seconds per category (5 pages)

### Database Efficiency

- **Unique constraint on URL** - prevents duplicate inserts
- **Indexed columns:**
  - `category_id` - for category filtering
  - `url` - for duplicate checking
  - `created_at` - for sorting
- **Composite index** on `(category_id, created_at)` - for common queries

### Limits

- **Max pages: 5** (MVP) - typical: 80-150 stories per category
- **Links per page: all** - parsed but only valid story links saved
- **Title length: 2-200 chars** - filters invalid data

---

## Testing

### Manual Test with curl

```bash
# 1. Fetch categories first
curl -X POST http://localhost:8000/api/categories/fetch

# 2. Fetch stories for category 1
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{
    "category_id": 1,
    "max_pages": 5
  }'

# 3. List stories
curl "http://localhost:8000/api/stories/category/1?limit=10"

# 4. Get single story
curl http://localhost:8000/api/stories/1
```

### Run Test Script

```bash
cd backend
python test_stories.py
```

### Via Swagger UI

1. Open http://localhost:8000/docs
2. Find `POST /api/stories/fetch`
3. Click "Try it out"
4. Enter: `{"category_id": 1, "max_pages": 5}`
5. Click "Execute"

---

## Summary

✅ Full Stories feature implementation  
✅ Pagination support (max 5 pages)  
✅ Data cleaning & duplicate detection  
✅ Comprehensive logging  
✅ Database verification ready  

**Ready for:** Frontend integration or Jobs feature next.
