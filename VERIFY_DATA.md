# Verify Data in PostgreSQL

## Connect to Database

```bash
# Using docker
docker exec -it crawl_truyen_postgres psql -U crawl_user -d crawl_truyen

# Or direct connection (if running locally)
psql -h localhost -U crawl_user -d crawl_truyen
```

Password: `crawl_password`

---

## SQL Queries to Verify Data

### 1. Check if categories table exists
```sql
\dt categories
```

Expected output:
```
           List of relations
 Schema | Name | Type | Owner
--------+----------+-------+-----------
 public | categories | table | crawl_user
```

### 2. Count total categories
```sql
SELECT COUNT(*) as total_categories FROM categories;
```

### 3. View all categories
```sql
SELECT id, name, slug, external_id, created_at FROM categories ORDER BY name;
```

Example output:
```
 id |      name      |      slug      |   external_id   |         created_at
----+----------------+----------------+-----------------+----------------------------
  1 | Kiếm Hiệp      | kiem-hiep      | kiem-hiep       | 2024-04-23 10:30:15.123456
  2 | Tiên Hiệp      | tien-hiep      | tien-hiep       | 2024-04-23 10:30:15.234567
  3 | Huyền Huyễn    | huyen-huyen    | huyen-huyen     | 2024-04-23 10:30:15.345678
  ...
```

### 4. Check for duplicates
```sql
SELECT slug, COUNT(*) as count FROM categories GROUP BY slug HAVING COUNT(*) > 1;
```

Expected: Empty result (no duplicates)

### 5. Find categories with invalid names (too short or too long)
```sql
SELECT id, name, LENGTH(name) as name_length 
FROM categories 
WHERE LENGTH(name) < 2 OR LENGTH(name) > 100
ORDER BY name_length;
```

Expected: Empty result

### 6. Show detailed category info
```sql
SELECT 
  id,
  name,
  slug,
  external_id,
  created_at,
  LENGTH(name) as name_length
FROM categories 
ORDER BY created_at DESC 
LIMIT 10;
```

### 7. Backup categories (export to CSV)
```sql
\COPY (SELECT id, name, slug, external_id FROM categories ORDER BY name) 
TO '/tmp/categories.csv' WITH CSV HEADER;
```

### 8. Check database size
```sql
SELECT 
  schemaname,
  tablename,
  pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) AS size
FROM pg_tables 
WHERE tablename = 'categories';
```

### 9. View table structure
```sql
\d categories
```

Expected output:
```
       Table "public.categories"
    Column    |            Type             | Collation | Nullable | Default
--------------+-----------------------------+-----------+----------+---------
 id           | integer                     |           | not null | nextval
 name         | character varying           |           |          |
 slug         | character varying           |           |          |
 external_id  | character varying           |           |          |
 created_at   | timestamp without time zone |           |          | now()
Indexes:
    "categories_pkey" PRIMARY KEY, btree (id)
    "categories_external_id_key" UNIQUE, btree (external_id)
    "categories_name_key" UNIQUE, btree (name)
    "categories_slug_key" UNIQUE, btree (slug)
```

### 10. Check creation timestamp
```sql
SELECT 
  MIN(created_at) as oldest,
  MAX(created_at) as newest,
  CURRENT_TIMESTAMP as now
FROM categories;
```

---

## Example Response from API

When you call `POST /api/categories/fetch`, you'll get:

```json
{
  "status": "success",
  "message": "Fetched and saved 15 categories",
  "count": 15,
  "new_count": 15
}
```

On subsequent calls (no new categories):
```json
{
  "status": "success",
  "message": "Fetched and saved 15 categories",
  "count": 15,
  "new_count": 0
}
```

---

## Expected Log Output

When crawler runs, you should see logs like:

```
2024-04-23 10:30:15 | INFO     | app.services.crawler | [CRAWL] Starting category fetch from https://metruyenchu.com
2024-04-23 10:30:16 | DEBUG    | app.services.crawler | [CRAWL] Found 20 links with selector: a[href*="/the-loai/"]
2024-04-23 10:30:16 | INFO     | app.services.crawler | [CRAWL] Total links found: 20
2024-04-23 10:30:16 | INFO     | app.services.crawler | [CRAWL] 1. Tiên Hiệp → tien-hiep
2024-04-23 10:30:16 | INFO     | app.services.crawler | [CRAWL] 2. Kiếm Hiệp → kiem-hiep
2024-04-23 10:30:16 | INFO     | app.services.crawler | [CRAWL] 3. Huyền Huyễn → huyen-huyen
2024-04-23 10:30:16 | INFO     | app.services.crawler | [CRAWL] ✓ Successfully fetched 15 categories
2024-04-23 10:30:16 | INFO     | app.routes.categories | [API] Crawled 15 categories, now saving to DB...
2024-04-23 10:30:16 | DEBUG    | app.routes.categories | [DB] Saving new category: Tiên Hiệp
2024-04-23 10:30:16 | DEBUG    | app.routes.categories | [DB] Saving new category: Kiếm Hiệp
2024-04-23 10:30:16 | INFO     | app.routes.categories | [API] ✓ Saved 15 new categories to database
```

---

## Quick Test Flow

1. Start backend:
   ```bash
   docker-compose up backend postgres redis
   ```

2. Call fetch endpoint:
   ```bash
   curl -X POST http://localhost:8000/api/categories/fetch
   ```

3. Check logs (should see all [CRAWL] and [API] messages)

4. Connect to PostgreSQL and run:
   ```sql
   SELECT COUNT(*) FROM categories;
   ```

5. List categories:
   ```sql
   SELECT name, slug FROM categories ORDER BY name LIMIT 10;
   ```

Done! ✓
