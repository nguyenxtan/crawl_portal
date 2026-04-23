# Story Selection - Examples & Responses

## Quick Test Flow

### 1. Ensure Stories Exist

```bash
# Fetch categories
curl -X POST http://localhost:8000/api/categories/fetch

# Fetch stories for category 1
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{"category_id": 1, "max_pages": 5}'
```

---

## API Examples

### Example 1: Select Stories

**Request:**
```bash
curl -X POST http://localhost:8000/api/stories/select \
  -H "Content-Type: application/json" \
  -d '{
    "story_ids": [1, 2, 3, 5, 8]
  }'
```

**Response (200 OK):**
```json
{
  "status": "success",
  "message": "Selected 5 stories",
  "count": 5
}
```

**Logs:**
```
INFO     | stories  | [API] POST /api/stories/select - selecting 5 stories
INFO     | stories  | [API] Found 5 stories to select
DEBUG    | stories  | [DB] Selected story: Võ Luyện Đỉnh Phong
DEBUG    | stories  | [DB] Selected story: Đấu Phá Thương Khung
DEBUG    | stories  | [DB] Selected story: Tiên Nghịch
DEBUG    | stories  | [DB] Selected story: Kiếp Dị Nhân
DEBUG    | stories  | [DB] Selected story: Anh Hùng Liên Minh
INFO     | stories  | [API] ✓ Selected 5 stories (total in request: 5)
```

---

### Example 2: Select Same Stories Again (Already Selected)

**Request (same as before):**
```bash
curl -X POST http://localhost:8000/api/stories/select \
  -H "Content-Type: application/json" \
  -d '{
    "story_ids": [1, 2, 3, 5, 8]
  }'
```

**Response (200 OK - count is 0 since already selected):**
```json
{
  "status": "success",
  "message": "Selected 0 stories",
  "count": 0
}
```

---

### Example 3: Get Selected Stories Only

**Request:**
```bash
curl "http://localhost:8000/api/stories?selected=true&limit=10"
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
    "id": 5,
    "title": "Anh Hùng Liên Minh",
    "url": "https://metruyenchu.com/story/anh-hung-lien-minh",
    "category_id": 1
  },
  {
    "id": 8,
    "title": "Cửu Châu Huyền Chiêu Lục",
    "url": "https://metruyenchu.com/story/cuu-chau-huyen-chieu-luc",
    "category_id": 1
  }
]
```

---

### Example 4: Get Unselected Stories Only

**Request:**
```bash
curl "http://localhost:8000/api/stories?selected=false&limit=5"
```

**Response (200 OK):**
```json
[
  {
    "id": 4,
    "title": "Xuyên Không Xã Hội",
    "url": "https://metruyenchu.com/story/xuyen-khong-xa-hoi",
    "category_id": 1
  },
  {
    "id": 6,
    "title": "Công Thủ Thế Giới",
    "url": "https://metruyenchu.com/story/cong-thu-the-gioi",
    "category_id": 1
  },
  {
    "id": 7,
    "title": "Một Kiếp Hương Lưu",
    "url": "https://metruyenchu.com/story/mot-kiep-huong-liu",
    "category_id": 1
  },
  {
    "id": 9,
    "title": "Tiên Tài Dị Sở",
    "url": "https://metruyenchu.com/story/tien-tai-di-so",
    "category_id": 1
  },
  {
    "id": 10,
    "title": "Kiếm Tiên Tìm Kiếm",
    "url": "https://metruyenchu.com/story/kiem-tian-tim-kiem",
    "category_id": 1
  }
]
```

---

### Example 5: Get Selection Statistics

**Request:**
```bash
curl http://localhost:8000/api/stories/selection/count
```

**Response (200 OK):**
```json
{
  "total": 361,
  "selected": 5,
  "unselected": 356,
  "percentage": 1.39
}
```

---

### Example 6: Get Selection Stats for Category 1

**Request:**
```bash
curl "http://localhost:8000/api/stories/selection/count?category_id=1"
```

**Response (200 OK):**
```json
{
  "total": 87,
  "selected": 5,
  "unselected": 82,
  "percentage": 5.75
}
```

---

### Example 7: Deselect Stories

**Request:**
```bash
curl -X POST http://localhost:8000/api/stories/deselect \
  -H "Content-Type: application/json" \
  -d '{
    "story_ids": [5, 8]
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

**Logs:**
```
INFO     | stories  | [API] POST /api/stories/deselect - deselecting 2 stories
INFO     | stories  | [API] Found 2 stories to deselect
DEBUG    | stories  | [DB] Deselected story: Anh Hùng Liên Minh
DEBUG    | stories  | [DB] Deselected story: Cửu Châu Huyền Chiêu Lục
INFO     | stories  | [API] ✓ Deselected 2 stories
```

---

### Example 8: Check Stats After Deselect

**Request:**
```bash
curl "http://localhost:8000/api/stories/selection/count?category_id=1"
```

**Response (200 OK - 2 fewer selected):**
```json
{
  "total": 87,
  "selected": 3,
  "unselected": 84,
  "percentage": 3.45
}
```

---

### Example 9: Clear All Selections

**Request:**
```bash
curl -X POST http://localhost:8000/api/stories/clear-selection
```

**Response (200 OK):**
```json
{
  "status": "success",
  "message": "Cleared selection for 5 stories",
  "updated_count": 5
}
```

**Logs:**
```
INFO     | stories  | [API] Clearing selection for all stories
INFO     | stories  | [API] ✓ Cleared selection for 5 stories
```

---

### Example 10: Verify All Cleared

**Request:**
```bash
curl http://localhost:8000/api/stories/selection/count
```

**Response (200 OK):**
```json
{
  "total": 361,
  "selected": 0,
  "unselected": 361,
  "percentage": 0
}
```

---

## Database Queries & Examples

### Connect to PostgreSQL

```bash
docker exec -it crawl_truyen_postgres psql -U crawl_user -d crawl_truyen
```

---

### Query 1: List All Selected Stories

```sql
SELECT id, title, category_id, created_at
FROM stories
WHERE is_selected = true
ORDER BY created_at DESC;
```

**Output:**
```
 id |              title              | category_id |         created_at
----+---------------------------------+-------------+----------------------------
  1 | Võ Luyện Đỉnh Phong             |           1 | 2024-04-23 10:45:48.012345
  2 | Đấu Phá Thương Khung            |           1 | 2024-04-23 10:45:49.901234
  3 | Tiên Nghịch                     |           1 | 2024-04-23 10:45:50.890123
(3 rows)
```

---

### Query 2: Count Selected vs Unselected

```sql
SELECT 
  is_selected,
  COUNT(*) as count
FROM stories
GROUP BY is_selected;
```

**Output:**
```
 is_selected | count
-------------+-------
 f           |   356
 t           |     5
(2 rows)
```

---

### Query 3: Selection Stats per Category

```sql
SELECT 
  c.id,
  c.name,
  COUNT(s.id) as total,
  SUM(CASE WHEN s.is_selected THEN 1 ELSE 0 END) as selected,
  ROUND(100.0 * SUM(CASE WHEN s.is_selected THEN 1 ELSE 0 END) / COUNT(s.id), 2) as pct
FROM categories c
LEFT JOIN stories s ON c.id = s.category_id
GROUP BY c.id, c.name
ORDER BY selected DESC;
```

**Output:**
```
 id |      name      | total | selected | pct
----+----------------+-------+----------+-------
  1 | Tiên Hiệp      |    87 |        3 |  3.45
  2 | Kiếm Hiệp      |    64 |        0 |  0.00
  3 | Huyền Huyễn    |    52 |        0 |  0.00
  4 | Linh Dị        |    45 |        0 |  0.00
  5 | Ngôn Tình      |    38 |        0 |  0.00
```

---

### Query 4: Select All Stories from Category 1

```sql
UPDATE stories SET is_selected = true WHERE category_id = 1;
```

---

### Query 5: Get Selected Stories with Category Details

```sql
SELECT 
  s.id,
  s.title,
  c.name as category_name,
  s.url,
  s.created_at
FROM stories s
JOIN categories c ON s.category_id = c.id
WHERE s.is_selected = true
ORDER BY s.created_at DESC;
```

**Output:**
```
 id |              title              |      category_name      |                        url                        |         created_at
----+---------------------------------+-------------------------+----------------------------------------------------+----------------------------
  1 | Võ Luyện Đỉnh Phong             | Tiên Hiệp               | https://metruyenchu.com/story/vo-luyen-dinh-phong | 2024-04-23 10:45:48.012345
  2 | Đấu Phá Thương Khung            | Tiên Hiệp               | https://metruyenchu.com/story/dau-pha-thuong-khung | 2024-04-23 10:45:49.901234
  3 | Tiên Nghịch                     | Tiên Hiệp               | https://metruyenchu.com/story/tien-nghich         | 2024-04-23 10:45:50.890123
```

---

### Query 6: Check is_selected Column

```sql
\d stories
```

**Output:**
```
      Table "public.stories"
  Column   |            Type             | Collation | Nullable | Default
-----------+-----------------------------+-----------+----------+---------
 id        | integer                     |           | not null | nextval
 category_id | integer                   |           | not null |
 title     | character varying           |           | not null |
 url       | character varying           |           | not null |
 is_selected | boolean                   |           |          | false
 created_at | timestamp without time zone |           |          | now()

Indexes:
    "stories_pkey" PRIMARY KEY, btree (id)
    "stories_url_key" UNIQUE, btree (url)
    "idx_category_created" btree (category_id, created_at)
    "idx_category_id" btree (category_id)
    "idx_created_at" btree (created_at)
    "idx_selected" btree (is_selected)
    "idx_selected_category" btree (is_selected, category_id)
```

---

## Testing with curl

```bash
# 1. Select some stories
curl -X POST http://localhost:8000/api/stories/select \
  -H "Content-Type: application/json" \
  -d '{"story_ids": [1, 2, 3, 5, 8]}'

# 2. View selected (should show 5)
curl "http://localhost:8000/api/stories?selected=true"

# 3. View unselected (should show 82 from category 1)
curl "http://localhost:8000/api/stories?selected=false&category_id=1&limit=5"

# 4. Check stats
curl http://localhost:8000/api/stories/selection/count

# 5. Deselect some
curl -X POST http://localhost:8000/api/stories/deselect \
  -H "Content-Type: application/json" \
  -d '{"story_ids": [5, 8]}'

# 6. Check stats again
curl http://localhost:8000/api/stories/selection/count

# 7. Clear all
curl -X POST http://localhost:8000/api/stories/clear-selection

# 8. Final check
curl http://localhost:8000/api/stories/selection/count
```

---

## Summary

✅ Select/deselect stories individually  
✅ View selected/unselected stories separately  
✅ Get selection statistics  
✅ Clear selections  
✅ SQL verification queries  

**Ready for:** Jobs feature (progress tracking) or Frontend implementation.
