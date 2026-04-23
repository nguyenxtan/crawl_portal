# Stories API - Examples & Responses

## Quick Test Flow

### 1. Ensure Categories Exist

```bash
curl -X POST http://localhost:8000/api/categories/fetch
```

Response (if not already done):
```json
{
  "status": "success",
  "message": "Fetched and saved 15 categories",
  "count": 15,
  "new_count": 15
}
```

---

## API Examples

### Example 1: Fetch Stories for Category 1 (First Run)

**Request:**
```bash
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{
    "category_id": 1,
    "max_pages": 5
  }'
```

**Response (200 OK):**
```json
{
  "status": "success",
  "message": "Fetched and saved stories for Tiên Hiệp",
  "count": 87,
  "new_count": 87
}
```

**Logs (what you'll see):**
```
INFO     | crawler  | [CRAWL] Starting stories fetch from: https://metruyenchu.com/the-loai/tien-hiep
INFO     | crawler  | [CRAWL] Max pages: 5
INFO     | crawler  | [CRAWL] Fetching page 1: https://metruyenchu.com/the-loai/tien-hiep?page=1...
DEBUG    | crawler  | [CRAWL] Found 25 links on page 1
INFO     | crawler  | [CRAWL]   1. Võ Luyện Đỉnh Phong
INFO     | crawler  | [CRAWL]   2. Đấu Phá Thương Khung
INFO     | crawler  | [CRAWL]   3. Tiên Nghịch
INFO     | crawler  | [CRAWL] Page 1: Added 20 stories (total: 20)
INFO     | crawler  | [CRAWL] Fetching page 2: https://metruyenchu.com/the-loai/tien-hiep?page=2...
INFO     | crawler  | [CRAWL] Page 2: Added 20 stories (total: 40)
INFO     | crawler  | [CRAWL] Fetching page 3: https://metruyenchu.com/the-loai/tien-hiep?page=3...
INFO     | crawler  | [CRAWL] Page 3: Added 20 stories (total: 60)
INFO     | crawler  | [CRAWL] Fetching page 4: https://metruyenchu.com/the-loai/tien-hiep?page=4...
INFO     | crawler  | [CRAWL] Page 4: Added 15 stories (total: 75)
INFO     | crawler  | [CRAWL] Fetching page 5: https://metruyenchu.com/the-loai/tien-hiep?page=5...
INFO     | crawler  | [CRAWL] Page 5: Added 12 stories (total: 87)
INFO     | crawler  | [CRAWL] ✓ Finished fetching stories. Total: 87
INFO     | stories  | [API] Crawled 87 stories, now saving to DB...
DEBUG    | stories  | [DB] New story: Võ Luyện Đỉnh Phong
DEBUG    | stories  | [DB] New story: Đấu Phá Thương Khung
...
INFO     | stories  | [API] ✓ Saved 87 new stories to database (total crawled: 87)
```

---

### Example 2: Fetch Same Category Again (No New Stories)

**Request (same as before):**
```bash
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{
    "category_id": 1,
    "max_pages": 5
  }'
```

**Response (200 OK):**
```json
{
  "status": "success",
  "message": "Fetched and saved stories for Tiên Hiệp",
  "count": 87,
  "new_count": 0
}
```

**Logs (notice new_count: 0):**
```
INFO     | crawler  | [CRAWL] Starting stories fetch from: https://metruyenchu.com/the-loai/tien-hiep
...
INFO     | crawler  | [CRAWL] ✓ Finished fetching stories. Total: 87
INFO     | stories  | [API] Crawled 87 stories, now saving to DB...
DEBUG    | stories  | [SKIP] Story already exists: https://metruyenchu.com/story/vo-luyen-dinh-phong
DEBUG    | stories  | [SKIP] Story already exists: https://metruyenchu.com/story/dau-pha-thuong-khung
...
INFO     | stories  | [API] ✓ Saved 0 new stories to database (total crawled: 87)
```

---

### Example 3: Fetch Different Category

**Request:**
```bash
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{
    "category_id": 2,
    "max_pages": 5
  }'
```

**Response (200 OK):**
```json
{
  "status": "success",
  "message": "Fetched and saved stories for Kiếm Hiệp",
  "count": 64,
  "new_count": 64
}
```

---

### Example 4: List Stories from Category 1

**Request (with pagination):**
```bash
curl "http://localhost:8000/api/stories/category/1?skip=0&limit=10"
```

**Response (200 OK):**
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
  },
  {
    "id": 4,
    "title": "Kiếp Dị Nhân",
    "url": "https://metruyenchu.com/story/kiep-di-nhan",
    "category_id": 1
  },
  {
    "id": 5,
    "title": "Anh Hùng Liên Minh",
    "url": "https://metruyenchu.com/story/anh-hung-lien-minh",
    "category_id": 1
  },
  {
    "id": 6,
    "title": "Xuyên Không Xã Hội",
    "url": "https://metruyenchu.com/story/xuyen-khong-xa-hoi",
    "category_id": 1
  },
  {
    "id": 7,
    "title": "Công Thủ Thế Giới",
    "url": "https://metruyenchu.com/story/cong-thu-the-gioi",
    "category_id": 1
  },
  {
    "id": 8,
    "title": "Cửu Châu Huyền Chiêu Lục",
    "url": "https://metruyenchu.com/story/cuu-chau-huyen-chieu-luc",
    "category_id": 1
  },
  {
    "id": 9,
    "title": "Một Kiếp Hương Lưu",
    "url": "https://metruyenchu.com/story/mot-kiep-huong-liu",
    "category_id": 1
  },
  {
    "id": 10,
    "title": "Tiên Tài Dị Sở",
    "url": "https://metruyenchu.com/story/tien-tai-di-so",
    "category_id": 1
  }
]
```

---

### Example 5: Get Single Story

**Request:**
```bash
curl http://localhost:8000/api/stories/1
```

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Võ Luyện Đỉnh Phong",
  "url": "https://metruyenchu.com/story/vo-luyen-dinh-phong",
  "category_id": 1
}
```

---

### Example 6: Invalid Category ID

**Request:**
```bash
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{
    "category_id": 999
  }'
```

**Response (404 Not Found):**
```json
{
  "detail": "Category 999 not found"
}
```

---

### Example 7: Invalid Story ID

**Request:**
```bash
curl http://localhost:8000/api/stories/999
```

**Response (404 Not Found):**
```json
{
  "detail": "Story not found"
}
```

---

## Database Queries & Verification

### Connect to PostgreSQL

```bash
docker exec -it crawl_truyen_postgres psql -U crawl_user -d crawl_truyen
```

---

### Query 1: Count Stories per Category

```sql
SELECT 
  c.id,
  c.name as category_name,
  COUNT(s.id) as story_count
FROM categories c
LEFT JOIN stories s ON c.id = s.category_id
GROUP BY c.id, c.name
ORDER BY story_count DESC;
```

**Expected Output:**
```
 id |      category_name      | story_count
----+-------------------------+-------------
  1 | Tiên Hiệp               |          87
  2 | Kiếm Hiệp               |          64
  3 | Huyền Huyễn             |          52
  4 | Linh Dị                 |          45
  5 | Ngôn Tình               |          38
```

---

### Query 2: View Latest Stories from Category 1

```sql
SELECT 
  id,
  title,
  url,
  created_at
FROM stories
WHERE category_id = 1
ORDER BY created_at DESC
LIMIT 10;
```

**Expected Output:**
```
 id |              title              |                        url                        |         created_at
----+---------------------------------+----------------------------------------------------+----------------------------
 87 | Tiên Tài Dị Sở                  | https://metruyenchu.com/story/tien-tai-di-so     | 2024-04-23 10:45:57.123456
 86 | Một Kiếp Hương Lưu              | https://metruyenchu.com/story/mot-kiep-huong-liu | 2024-04-23 10:45:56.234567
 85 | Công Thủ Thế Giới               | https://metruyenchu.com/story/cong-thu-the-gioi  | 2024-04-23 10:45:55.345678
 84 | Cửu Châu Huyền Chiêu Lục        | https://metruyenchu.com/story/cuu-chau-huyen-... | 2024-04-23 10:45:54.456789
 83 | Xuyên Không Xã Hội              | https://metruyenchu.com/story/xuyen-khong-xa-hoi | 2024-04-23 10:45:53.567890
 82 | Anh Hùng Liên Minh              | https://metruyenchu.com/story/anh-hung-lien-minh | 2024-04-23 10:45:52.678901
 81 | Kiếp Dị Nhân                    | https://metruyenchu.com/story/kiep-di-nhan       | 2024-04-23 10:45:51.789012
  4 | Tiên Nghịch                     | https://metruyenchu.com/story/tien-nghich        | 2024-04-23 10:45:50.890123
  2 | Đấu Phá Thương Khung            | https://metruyenchu.com/story/dau-pha-thuong-khung | 2024-04-23 10:45:49.901234
  1 | Võ Luyện Đỉnh Phong             | https://metruyenchu.com/story/vo-luyen-dinh-phong | 2024-04-23 10:45:48.012345
```

---

### Query 3: Find Duplicate URLs (Should Be Empty)

```sql
SELECT 
  url,
  COUNT(*) as count,
  STRING_AGG(id::text, ',') as story_ids
FROM stories
GROUP BY url
HAVING COUNT(*) > 1;
```

**Expected Output:** (empty - no duplicates)
```
 url | count | story_ids
-----+-------+-----------
(0 rows)
```

---

### Query 4: Find Invalid Story Titles

```sql
SELECT 
  id,
  title,
  LENGTH(title) as title_length,
  category_id
FROM stories
WHERE LENGTH(title) < 2 OR LENGTH(title) > 200;
```

**Expected Output:** (empty - all titles valid)
```
 id | title | title_length | category_id
----+-------+--------------+-------------
(0 rows)
```

---

### Query 5: Stories Added in Last Hour

```sql
SELECT 
  id,
  title,
  category_id,
  created_at
FROM stories
WHERE created_at > NOW() - INTERVAL '1 hour'
ORDER BY created_at DESC;
```

**Expected Output:**
```
 id |                title                 | category_id |         created_at
----+---------------------------------------+-------------+----------------------------
 87 | Tiên Tài Dị Sở                       |           1 | 2024-04-23 10:45:57.123456
 86 | Một Kiếp Hương Lưu                   |           1 | 2024-04-23 10:45:56.234567
 ...
```

---

### Query 6: Stories Table Structure

```sql
\d stories
```

**Expected Output:**
```
      Table "public.stories"
  Column   |            Type             | Collation | Nullable | Default
-----------+-----------------------------+-----------+----------+---------
 id        | integer                     |           | not null | nextval
 category_id | integer                   |           | not null |
 title     | character varying           |           | not null |
 url       | character varying           |           | not null |
 created_at | timestamp without time zone |           |          | now()

Indexes:
    "stories_pkey" PRIMARY KEY, btree (id)
    "stories_url_key" UNIQUE, btree (url)
    "idx_category_created" btree (category_id, created_at)
    "idx_category_id" btree (category_id)
    "idx_created_at" btree (created_at)

Foreign-key constraints:
    "stories_category_id_fkey" FOREIGN KEY (category_id) REFERENCES categories(id)
```

---

### Query 7: Total Statistics

```sql
SELECT 
  (SELECT COUNT(*) FROM categories) as total_categories,
  (SELECT COUNT(*) FROM stories) as total_stories,
  (SELECT COUNT(DISTINCT category_id) FROM stories) as categories_with_stories,
  (SELECT AVG(story_count) FROM (
    SELECT COUNT(*) as story_count FROM stories GROUP BY category_id
  ) sub) as avg_stories_per_category;
```

**Expected Output:**
```
 total_categories | total_stories | categories_with_stories | avg_stories_per_stories
------------------+---------------+-------------------------+------------------------
               15 |           361 |                       4 |                  90.25
```

---

## Performance Notes

- **Crawl Time:** ~5-10 seconds per category (5 pages)
- **Rate Limit:** 1 second between page requests
- **Database Writes:** Batch insert all stories per crawl
- **Duplicate Check:** O(1) via URL UNIQUE constraint

---

## Next Steps

✅ Categories backend  
✅ Stories backend  

Next:
- [ ] Jobs feature (progress tracking)
- [ ] Frontend implementation
- [ ] Full integration test

See: **STORIES_BACKEND.md** for complete documentation.
