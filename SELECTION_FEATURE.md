# Story Selection Feature

## Overview

Added story selection functionality to mark stories for crawling/processing.

**Features:**
- ✅ Select individual stories by ID
- ✅ Deselect individual stories
- ✅ Clear all selections (global or by category)
- ✅ Filter stories by selection status
- ✅ View selection statistics

---

## Database Changes

### Stories Table Update

```sql
ALTER TABLE stories ADD COLUMN is_selected BOOLEAN DEFAULT FALSE;
CREATE INDEX idx_selected ON stories(is_selected);
CREATE INDEX idx_selected_category ON stories(is_selected, category_id);
```

**New Column:**
- `is_selected` (BOOLEAN) - Default: FALSE
- Indexed for fast filtering

---

## API Endpoints

### 1. Select Stories

**Endpoint:** `POST /api/stories/select`

**Request:**
```bash
curl -X POST http://localhost:8000/api/stories/select \
  -H "Content-Type: application/json" \
  -d '{
    "story_ids": [1, 2, 3, 5, 8]
  }'
```

**Request Body:**
```json
{
  "story_ids": [1, 2, 3, 5, 8]
}
```

**Response (200 OK):**
```json
{
  "status": "success",
  "message": "Selected 5 stories",
  "count": 5
}
```

**Response (Partial Success - some already selected):**
```json
{
  "status": "success",
  "message": "Selected 3 stories",
  "count": 3
}
```

**Error Response (No stories found):**
```json
{
  "detail": "No stories found with provided IDs"
}
```

---

### 2. Deselect Stories

**Endpoint:** `POST /api/stories/deselect`

**Request:**
```bash
curl -X POST http://localhost:8000/api/stories/deselect \
  -H "Content-Type: application/json" \
  -d '{
    "story_ids": [1, 2]
  }'
```

**Response (200 OK):**
```json
{
  "status": "success",
  "message": "Deselected 2 stories",
  "count": 2
}
```

---

### 3. Get Selected Stories Only

**Endpoint:** `GET /api/stories?selected=true`

**Request:**
```bash
curl "http://localhost:8000/api/stories?selected=true&limit=20"
```

**Query Parameters:**
- `selected` (boolean) - Filter by selection (true/false/null)
- `category_id` (integer, optional) - Filter by category
- `skip` (integer, default: 0) - Pagination offset
- `limit` (integer, default: 100) - Number of results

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

### 4. Get Unselected Stories

**Endpoint:** `GET /api/stories?selected=false`

**Request:**
```bash
curl "http://localhost:8000/api/stories?selected=false&limit=20"
```

**Response:** (Same format as selected stories)

---

### 5. Get All Stories (No Filter)

**Endpoint:** `GET /api/stories`

**Request:**
```bash
curl "http://localhost:8000/api/stories?category_id=1&limit=20"
```

**Response:** (All stories from category, both selected and unselected)

---

### 6. Clear All Selections

**Endpoint:** `POST /api/stories/clear-selection`

**Request (Clear all):**
```bash
curl -X POST http://localhost:8000/api/stories/clear-selection
```

**Request (Clear for specific category):**
```bash
curl -X POST "http://localhost:8000/api/stories/clear-selection?category_id=1"
```

**Response:**
```json
{
  "status": "success",
  "message": "Cleared selection for 87 stories",
  "updated_count": 87
}
```

---

### 7. Get Selection Statistics

**Endpoint:** `GET /api/stories/selection/count`

**Request (Overall stats):**
```bash
curl http://localhost:8000/api/stories/selection/count
```

**Response:**
```json
{
  "total": 361,
  "selected": 35,
  "unselected": 326,
  "percentage": 9.69
}
```

**Request (Stats for category 1):**
```bash
curl "http://localhost:8000/api/stories/selection/count?category_id=1"
```

**Response:**
```json
{
  "total": 87,
  "selected": 15,
  "unselected": 72,
  "percentage": 17.24
}
```

---

## Database Queries

### Connect to PostgreSQL

```bash
docker exec -it crawl_truyen_postgres psql -U crawl_user -d crawl_truyen
```

### Count Selected Stories

```sql
SELECT COUNT(*) as selected_count FROM stories WHERE is_selected = true;
```

**Output:**
```
 selected_count
----------------
             35
(1 row)
```

### List Selected Stories

```sql
SELECT id, title, category_id, is_selected, created_at
FROM stories
WHERE is_selected = true
ORDER BY created_at DESC;
```

**Output:**
```
 id |              title              | category_id | is_selected |         created_at
----+---------------------------------+-------------+-------------+----------------------------
  1 | Võ Luyện Đỉnh Phong             |           1 | t           | 2024-04-23 10:45:48.012345
  2 | Đấu Phá Thương Khung            |           1 | t           | 2024-04-23 10:45:49.901234
  3 | Tiên Nghịch                     |           1 | t           | 2024-04-23 10:45:50.890123
```

### Selection Statistics per Category

```sql
SELECT 
  c.id,
  c.name as category_name,
  COUNT(s.id) as total_stories,
  SUM(CASE WHEN s.is_selected THEN 1 ELSE 0 END) as selected_stories,
  ROUND(
    100.0 * SUM(CASE WHEN s.is_selected THEN 1 ELSE 0 END) / COUNT(s.id),
    2
  ) as percentage_selected
FROM categories c
LEFT JOIN stories s ON c.id = s.category_id
GROUP BY c.id, c.name
ORDER BY percentage_selected DESC;
```

**Output:**
```
 id |      category_name      | total_stories | selected_stories | percentage_selected
----+-------------------------+---------------+------------------+---------------------
  1 | Tiên Hiệp               |            87 |               15 |               17.24
  2 | Kiếm Hiệp               |            64 |               10 |               15.63
  3 | Huyền Huyễn             |            52 |                7 |               13.46
  4 | Linh Dị                 |            45 |                2 |                4.44
  5 | Ngôn Tình               |            38 |                1 |                2.63
```

### Select All Stories from a Category

```sql
UPDATE stories
SET is_selected = true
WHERE category_id = 1;
```

### Deselect All Stories from a Category

```sql
UPDATE stories
SET is_selected = false
WHERE category_id = 1;
```

### Find Duplicate Selections (if any)

```sql
SELECT id, COUNT(*) FROM stories WHERE is_selected = true GROUP BY id HAVING COUNT(*) > 1;
```

---

## Example Workflow

### 1. Start with Fresh Data

```bash
# Start all services
docker-compose up

# Fetch categories
curl -X POST http://localhost:8000/api/categories/fetch

# Fetch stories for category 1
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{"category_id": 1, "max_pages": 5}'
```

### 2. Select Stories for Crawling

```bash
# Select first 10 stories from category 1
curl -X POST http://localhost:8000/api/stories/select \
  -H "Content-Type: application/json" \
  -d '{"story_ids": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]}'
```

### 3. View Selected Stories

```bash
# Get selected stories
curl "http://localhost:8000/api/stories?selected=true&limit=20"

# Get selection stats
curl http://localhost:8000/api/stories/selection/count
```

### 4. Deselect if Needed

```bash
# Deselect specific stories
curl -X POST http://localhost:8000/api/stories/deselect \
  -H "Content-Type: application/json" \
  -d '{"story_ids": [5, 6]}'
```

### 5. Clear All Selections (Start Over)

```bash
curl -X POST http://localhost:8000/api/stories/clear-selection
```

---

## Logging

### Log Output Examples

**Select operation:**
```
INFO     | stories  | [API] POST /api/stories/select - selecting 5 stories
INFO     | stories  | [API] Found 5 stories to select
DEBUG    | stories  | [DB] Selected story: Võ Luyện Đỉnh Phong
DEBUG    | stories  | [DB] Selected story: Đấu Phá Thương Khung
INFO     | stories  | [API] ✓ Selected 5 stories
```

**Clear selection:**
```
INFO     | stories  | [API] Clearing selection for all stories
INFO     | stories  | [API] ✓ Cleared selection for 35 stories
```

---

## Performance Notes

**Indexes:**
- `is_selected` - For quick boolean filtering
- `(is_selected, category_id)` - For combined queries
- Existing `category_id` index for category filtering

**Query Performance:**
- Getting selected stories: O(1) with index
- Getting stats: O(n) aggregation (acceptable for reasonable dataset)
- Selecting/deselecting: O(n) for given IDs (batch update)

---

## Testing

### Run Test Script

```bash
cd backend
python test_selection.py
```

### Manual Testing via Swagger UI

1. Go to http://localhost:8000/docs
2. Find `POST /api/stories/select`
3. Try different operations

### curl Examples

```bash
# Select stories
curl -X POST http://localhost:8000/api/stories/select \
  -H "Content-Type: application/json" \
  -d '{"story_ids": [1, 2, 3]}'

# Get selected
curl "http://localhost:8000/api/stories?selected=true"

# Get stats
curl http://localhost:8000/api/stories/selection/count

# Clear selection
curl -X POST http://localhost:8000/api/stories/clear-selection

# Check stats again
curl http://localhost:8000/api/stories/selection/count
```

---

## Summary

✅ Database schema updated with is_selected field  
✅ Select/deselect endpoints implemented  
✅ Filter by selection status  
✅ Selection statistics  
✅ Clear selections  
✅ Comprehensive logging  
✅ SQL queries for verification  

**Ready for:** Jobs feature (track crawling progress of selected stories) or Frontend implementation.
