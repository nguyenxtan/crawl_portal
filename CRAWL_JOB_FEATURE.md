# Crawl Job Feature

## Overview

Implemented job management system for processing selected stories with progress tracking.

**Features:**
- ✅ Create crawl jobs
- ✅ Track progress (0-100%)
- ✅ Process selected stories
- ✅ Job status (pending, running, done, failed)
- ✅ Job statistics
- ✅ Comprehensive logging

---

## Database Changes

### Jobs Table Update

**Renamed fields:**
- `total` → `total_items` (clarity)
- `completed` → `processed_items` (clarity)

**New fields:**
- All improvements maintain backward compatibility

**Indexes:**
- `status` - For filtering by job status
- `created_at`, `updated_at` - For sorting
- `(status, created_at)` - For common queries

---

## API Endpoints

### 1. Start Crawl Job

**Endpoint:** `POST /api/crawl/start`

**Description:** Create and run a crawl job for all selected stories

**Request:**
```bash
curl -X POST http://localhost:8000/api/crawl/start \
  -H "Content-Type: application/json" \
  -d '{}'
```

**Response (200 OK - Success):**
```json
{
  "status": "success",
  "message": "Crawl job completed - Processed 5/5 stories",
  "job_id": 1,
  "total_stories": 5
}
```

**Response (Success - No Stories Selected):**
```json
{
  "status": "skipped",
  "message": "No stories selected for crawling",
  "job_id": 0,
  "total_stories": 0
}
```

**Workflow:**
1. Gets all stories where `is_selected = true`
2. Creates a Job record with `status="pending"`
3. Sets `status="running"` and starts processing
4. Loops through each story:
   - Logs story title and details
   - Updates `processed_items`
   - Calculates `progress` percentage
   - Saves to database
5. Sets `status="done"` and `progress=100.0` when finished
6. Records `completed_at` timestamp

---

### 2. Get All Jobs

**Endpoint:** `GET /api/jobs`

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
    "status": "running",
    "progress": 60.0,
    "total_items": 10,
    "processed_items": 6,
    "error_message": null,
    "created_at": "2024-04-23T10:51:00.345678",
    "updated_at": "2024-04-23T10:51:02.456789",
    "completed_at": null
  }
]
```

---

### 3. Get Specific Job

**Endpoint:** `GET /api/jobs/{job_id}`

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

**Error Response (404 Not Found):**
```json
{
  "detail": "Job not found"
}
```

---

### 4. Get Job Statistics

**Endpoint:** `GET /api/jobs/stats`

**Request:**
```bash
curl http://localhost:8000/api/jobs/stats
```

**Response (200 OK):**
```json
{
  "total_jobs": 3,
  "pending": 0,
  "running": 1,
  "done": 2,
  "failed": 0
}
```

---

## Job Processing Flow

### Example: Processing 5 Selected Stories

```
1. API Call: POST /api/crawl/start
   ↓
2. Get selected stories (is_selected = true)
   Found: 5 stories
   ↓
3. Create Job
   ID: 1
   Type: story
   Status: pending
   Progress: 0%
   ↓
4. Start processing
   Status: running
   ↓
5. Process each story:
   
   Story 1: "Võ Luyện Đỉnh Phong"
   Progress: 1/5 (20%)
   
   Story 2: "Đấu Phá Thương Khung"
   Progress: 2/5 (40%)
   
   Story 3: "Tiên Nghịch"
   Progress: 3/5 (60%)
   
   Story 4: "Kiếp Dị Nhân"
   Progress: 4/5 (80%)
   
   Story 5: "Anh Hùng Liên Minh"
   Progress: 5/5 (100%)
   ↓
6. Job complete
   Status: done
   Progress: 100%
   Completed: 2024-04-23 10:50:05
```

---

## Logging

### Log Output Example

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
...
INFO     | crawl_job | [JOB] ============================================================
INFO     | crawl_job | [JOB] Crawl completed for job 1
INFO     | crawl_job | [JOB] Job 1 finished - Status: done, Progress: 100.0%
INFO     | jobs     | [API] ✓ Crawl job completed - ID: 1, Status: done
```

---

## Database Queries

### Connect to PostgreSQL

```bash
docker exec -it crawl_truyen_postgres psql -U crawl_user -d crawl_truyen
```

### View Jobs Table Structure

```sql
\d jobs
```

**Output:**
```
       Table "public.jobs"
     Column      |            Type             | Collation | Nullable | Default
-----------------+-----------------------------+-----------+----------+---------
 id              | integer                     |           | not null | nextval
 type            | character varying           |           | not null |
 status          | character varying           |           |          |
 progress        | double precision            |           |          |
 total_items     | integer                     |           |          |
 processed_items | integer                     |           |          |
 error_message   | character varying           |           |          |
 celery_task_id  | character varying           |           |          |
 created_at      | timestamp without time zone |           |          | now()
 updated_at      | timestamp without time zone |           |          | now()
 completed_at    | timestamp without time zone |           |          |

Indexes:
    "jobs_pkey" PRIMARY KEY, btree (id)
    "idx_status_created" btree (status, created_at)
    "idx_status" btree (status)
    "idx_type" btree (type)
    "idx_created_at" btree (created_at)
    "idx_updated_at" btree (updated_at)
```

### Get All Jobs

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

### Job Statistics

```sql
SELECT 
  status,
  COUNT(*) as count,
  AVG(progress) as avg_progress,
  MIN(created_at) as oldest,
  MAX(created_at) as newest
FROM jobs
GROUP BY status;
```

**Output:**
```
 status | count | avg_progress |         oldest          |         newest
--------+-------+--------------+-----------------------------+-----------------------------
 done   |     2 |          100 | 2024-04-23 10:50:00.123456 | 2024-04-23 10:51:00.345678
(2 rows)
```

### Find Running Jobs

```sql
SELECT id, type, progress, total_items, processed_items, updated_at
FROM jobs
WHERE status = 'running'
ORDER BY updated_at DESC;
```

### Get Job Duration

```sql
SELECT 
  id,
  type,
  status,
  EXTRACT(EPOCH FROM (completed_at - created_at)) as duration_seconds,
  total_items,
  processed_items
FROM jobs
WHERE completed_at IS NOT NULL
ORDER BY created_at DESC;
```

**Output:**
```
 id | type  | status | duration_seconds | total_items | processed_items
----+-------+--------+------------------+-------------+-----------------
  1 | story | done   |              5.1 |           5 |               5
  2 | story | done   |              3.1 |           3 |               3
```

---

## Testing

### Test Workflow

```bash
# 1. Start server
docker-compose up

# 2. Setup data (run in another terminal)
cd backend
python test_crawl_job.py

# This will:
# - Fetch categories
# - Fetch stories
# - Select 5 stories
# - Create crawl jobs
# - Display progress
# - Show final statistics
```

### Manual Testing

```bash
# 1. Check current selection
curl http://localhost:8000/api/stories/selection/count

# 2. Start crawl
curl -X POST http://localhost:8000/api/crawl/start -H "Content-Type: application/json" -d '{}'

# 3. Check jobs
curl http://localhost:8000/api/jobs

# 4. Get specific job details
curl http://localhost:8000/api/jobs/1

# 5. Get statistics
curl http://localhost:8000/api/jobs/stats
```

---

## Performance Notes

**Processing Speed:**
- ~1-2 seconds per story (minimal processing for MVP)
- Scales linearly with story count
- Example: 100 stories = ~100-200 seconds

**Future Improvements:**
- Use Celery for async processing
- Add batch processing
- Implement retry logic
- Add failure tracking
- Store chapter data as processed

---

## Summary

✅ Job creation and management  
✅ Progress tracking (0-100%)  
✅ Story processing loop  
✅ Status tracking  
✅ Comprehensive logging  
✅ Job statistics API  

**Next:** Frontend implementation to show jobs with live progress.
