# Crawl Job - Examples & Responses

## Quick Test Flow

### 1. Ensure Data Exists

```bash
# Setup categories and stories
curl -X POST http://localhost:8000/api/categories/fetch
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{"category_id": 1, "max_pages": 2}'

# Select some stories
curl -X POST http://localhost:8000/api/stories/select \
  -H "Content-Type: application/json" \
  -d '{"story_ids": [1, 2, 3, 4, 5]}'
```

---

## API Examples

### Example 1: Start Crawl Job (With Selected Stories)

**Request:**
```bash
curl -X POST http://localhost:8000/api/crawl/start \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Response (200 OK):**
```json
{
  "status": "success",
  "message": "Crawl job completed - Processed 5/5 stories",
  "job_id": 1,
  "total_stories": 5
}
```

**Logs (what you'll see):**
```
INFO     | jobs     | [API] POST /api/crawl/start - Starting crawl job
INFO     | jobs     | [API] Found 5 selected stories
DEBUG    | crawl_job | [JOB] Creating new crawl job - type: story
INFO     | crawl_job | [JOB] Job created - ID: 1, Type: story
INFO     | crawl_job | [JOB] Starting crawl job - ID: 1
INFO     | crawl_job | [JOB] Job 1 starting - Total stories: 5
INFO     | crawl_job | [JOB] ============================================================
INFO     | crawl_job | [JOB] [1/5] Processing: Võ Luyện Đỉnh Phong
DEBUG    | crawl_job | [JOB]   URL: https://metruyenchu.com/story/vo-luyen-dinh-phong
DEBUG    | crawl_job | [JOB]   Category ID: 1
INFO     | crawl_job | [JOB] Progress: 20.0% (1/5)
INFO     | crawl_job | [JOB] [2/5] Processing: Đấu Phá Thương Khung
DEBUG    | crawl_job | [JOB]   URL: https://metruyenchu.com/story/dau-pha-thuong-khung
DEBUG    | crawl_job | [JOB]   Category ID: 1
INFO     | crawl_job | [JOB] Progress: 40.0% (2/5)
INFO     | crawl_job | [JOB] [3/5] Processing: Tiên Nghịch
DEBUG    | crawl_job | [JOB]   URL: https://metruyenchu.com/story/tien-nghich
DEBUG    | crawl_job | [JOB]   Category ID: 1
INFO     | crawl_job | [JOB] Progress: 60.0% (3/5)
INFO     | crawl_job | [JOB] [4/5] Processing: Kiếp Dị Nhân
DEBUG    | crawl_job | [JOB]   URL: https://metruyenchu.com/story/kiep-di-nhan
DEBUG    | crawl_job | [JOB]   Category ID: 1
INFO     | crawl_job | [JOB] Progress: 80.0% (4/5)
INFO     | crawl_job | [JOB] [5/5] Processing: Anh Hùng Liên Minh
DEBUG    | crawl_job | [JOB]   URL: https://metruyenchu.com/story/anh-hung-lien-minh
DEBUG    | crawl_job | [JOB]   Category ID: 1
INFO     | crawl_job | [JOB] Progress: 100.0% (5/5)
INFO     | crawl_job | [JOB] ============================================================
INFO     | crawl_job | [JOB] Crawl completed for job 1
INFO     | crawl_job | [JOB] Job 1 finished - Status: done, Progress: 100.0%
INFO     | jobs     | [API] ✓ Crawl job completed - ID: 1, Status: done
```

---

### Example 2: Start Crawl (No Stories Selected)

**Request:**
```bash
curl -X POST http://localhost:8000/api/crawl/start \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Response (200 OK - Skipped):**
```json
{
  "status": "skipped",
  "message": "No stories selected for crawling",
  "job_id": 0,
  "total_stories": 0
}
```

**Logs:**
```
INFO     | jobs     | [API] POST /api/crawl/start - Starting crawl job
INFO     | jobs     | [API] Found 0 selected stories
WARNING  | crawl_job | [JOB] No selected stories found for job 0
```

---

### Example 3: Get All Jobs

**Request:**
```bash
curl http://localhost:8000/api/jobs
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "type": "story",
    "status": "done",
    "progress": 100.0,
    "total_items": 5,
    "processed_items": 5,
    "error_message": null,
    "created_at": "2024-04-23T10:50:00.123456",
    "updated_at": "2024-04-23T10:50:05.234567",
    "completed_at": "2024-04-23T10:50:05.234567"
  },
  {
    "id": 2,
    "type": "story",
    "status": "done",
    "progress": 100.0,
    "total_items": 3,
    "processed_items": 3,
    "error_message": null,
    "created_at": "2024-04-23T10:51:00.345678",
    "updated_at": "2024-04-23T10:51:03.456789",
    "completed_at": "2024-04-23T10:51:03.456789"
  }
]
```

---

### Example 4: Get Specific Job

**Request:**
```bash
curl http://localhost:8000/api/jobs/1
```

**Response (200 OK):**
```json
{
  "id": 1,
  "type": "story",
  "status": "done",
  "progress": 100.0,
  "total_items": 5,
  "processed_items": 5,
  "error_message": null,
  "created_at": "2024-04-23T10:50:00.123456",
  "updated_at": "2024-04-23T10:50:05.234567",
  "completed_at": "2024-04-23T10:50:05.234567"
}
```

**Summary:**
- Job processed 5 stories
- Took ~5 seconds
- Final progress: 100%
- Status: Done

---

### Example 5: Get Job Statistics

**Request:**
```bash
curl http://localhost:8000/api/jobs/stats
```

**Response (200 OK):**
```json
{
  "total_jobs": 2,
  "pending": 0,
  "running": 0,
  "done": 2,
  "failed": 0
}
```

---

### Example 6: Job Not Found

**Request:**
```bash
curl http://localhost:8000/api/jobs/999
```

**Response (404 Not Found):**
```json
{
  "detail": "Job not found"
}
```

---

## Database Examples

### Connect to PostgreSQL

```bash
docker exec -it crawl_truyen_postgres psql -U crawl_user -d crawl_truyen
```

### Query 1: View All Jobs

```sql
SELECT id, type, status, progress, total_items, processed_items, created_at, completed_at
FROM jobs
ORDER BY created_at DESC;
```

**Output:**
```
 id | type  | status | progress | total_items | processed_items |         created_at          |         completed_at
----+-------+--------+----------+-------------+-----------------+-----------------------------+-----------------------------
  1 | story | done   |      100 |           5 |               5 | 2024-04-23 10:50:00.123456 | 2024-04-23 10:50:05.234567
  2 | story | done   |      100 |           3 |               3 | 2024-04-23 10:51:00.345678 | 2024-04-23 10:51:03.456789
(2 rows)
```

### Query 2: Job Statistics

```sql
SELECT 
  status,
  COUNT(*) as count,
  AVG(progress) as avg_progress,
  SUM(total_items) as total_stories_processed
FROM jobs
GROUP BY status;
```

**Output:**
```
 status | count | avg_progress | total_stories_processed
--------+-------+--------------+------------------------
 done   |     2 |          100 |                       8
(2 rows)
```

### Query 3: Job Processing Time

```sql
SELECT 
  id,
  type,
  status,
  total_items,
  processed_items,
  EXTRACT(EPOCH FROM (completed_at - created_at)) as duration_seconds,
  ROUND(total_items::numeric / EXTRACT(EPOCH FROM (completed_at - created_at)), 2) as stories_per_second
FROM jobs
WHERE completed_at IS NOT NULL
ORDER BY created_at DESC;
```

**Output:**
```
 id | type  | status | total_items | processed_items | duration_seconds | stories_per_second
----+-------+--------+-------------+-----------------+------------------+--------------------
  1 | story | done   |           5 |               5 |              5.1 |               0.98
  2 | story | done   |           3 |               3 |              3.1 |               0.97
(2 rows)
```

### Query 4: Running Jobs (if any)

```sql
SELECT id, type, status, progress, total_items, processed_items, updated_at
FROM jobs
WHERE status = 'running'
ORDER BY updated_at DESC;
```

### Query 5: Count Stories Processed

```sql
SELECT 
  SUM(total_items) as total_stories_processed,
  SUM(processed_items) as stories_actually_processed,
  COUNT(*) as number_of_jobs
FROM jobs;
```

**Output:**
```
 total_stories_processed | stories_actually_processed | number_of_jobs
-------------------------+----------------------------+----------------
                       8 |                          8 |              2
(8 rows)
```

---

## Complete Workflow Example

### Step-by-Step Flow

```bash
# 1. Setup data
echo "1. Fetching categories..."
curl -X POST http://localhost:8000/api/categories/fetch

echo "2. Fetching stories..."
curl -X POST http://localhost:8000/api/stories/fetch \
  -H "Content-Type: application/json" \
  -d '{"category_id": 1, "max_pages": 2}'

echo "3. Selecting 5 stories..."
curl -X POST http://localhost:8000/api/stories/select \
  -H "Content-Type: application/json" \
  -d '{"story_ids": [1, 2, 3, 4, 5]}'

# 2. Check selection
echo "4. Checking selection stats..."
curl http://localhost:8000/api/stories/selection/count

# 3. Check initial jobs
echo "5. Initial job count..."
curl http://localhost:8000/api/jobs

# 4. Start crawl
echo "6. Starting crawl job..."
JOB_ID=$(curl -s -X POST http://localhost:8000/api/crawl/start \
  -H "Content-Type: application/json" \
  -d '{}' | jq .job_id)

echo "   Job ID: $JOB_ID"

# 5. Check job details
echo "7. Final job status..."
curl http://localhost:8000/api/jobs/$JOB_ID | jq '.'

# 6. Check overall stats
echo "8. Job statistics..."
curl http://localhost:8000/api/jobs/stats | jq '.'
```

---

## Performance Metrics

Based on logs, you can extract:

**Metrics from Logs:**
- Processing time per story (look at timestamps between log lines)
- Total job duration (from [JOB] Processing to completed)
- Progress rate

**Example Calculations:**
```
Total stories: 5
Job started: 10:50:00
Job ended: 10:50:05
Duration: 5 seconds
Rate: 1 story per second
```

---

## Summary

✅ Complete crawl job lifecycle  
✅ Progress tracking (0-100%)  
✅ Per-story logging  
✅ Job statistics  
✅ Database verification  

**Ready for:** Frontend implementation to display jobs with live progress updates.
