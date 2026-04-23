# Quick Start - Categories Backend

## 1. Start All Services (One Command)

```bash
docker-compose up
```

Wait for logs showing:
```
✓ API ready at http://0.0.0.0:8000
✓ Swagger UI at http://0.0.0.0:8000/docs
```

---

## 2. Test in Browser

Open: **http://localhost:3000**
- Should show login page (frontend not implemented yet, but backend is ready)

Open: **http://localhost:8000/docs**
- Interactive Swagger UI with all endpoints

---

## 3. Fetch Categories

### Option A: Using Swagger UI
1. Go to http://localhost:8000/docs
2. Find `POST /api/categories/fetch`
3. Click "Try it out"
4. Click "Execute"
5. See response with `count` and `new_count`

### Option B: Using curl
```bash
curl -X POST http://localhost:8000/api/categories/fetch
```

### Response
```json
{
  "status": "success",
  "message": "Fetched and saved 15 categories",
  "count": 15,
  "new_count": 15
}
```

---

## 4. List Categories

### Option A: Using Swagger UI
1. Go to http://localhost:8000/docs
2. Find `GET /api/categories`
3. Click "Try it out"
4. Click "Execute"
5. See list of categories

### Option B: Using curl
```bash
curl http://localhost:8000/api/categories
```

### Response
```json
[
  {"id": 1, "name": "Tiên Hiệp", "slug": "tien-hiep"},
  {"id": 2, "name": "Kiếm Hiệp", "slug": "kiem-hiep"},
  {"id": 3, "name": "Huyền Huyễn", "slug": "huyen-huyen"}
]
```

---

## 5. Verify Data in Database

### Connect to PostgreSQL
```bash
docker exec -it crawl_truyen_postgres psql -U crawl_user -d crawl_truyen
```

Password: `crawl_password`

### Check categories
```sql
-- Count categories
SELECT COUNT(*) FROM categories;

-- List all categories
SELECT id, name, slug FROM categories ORDER BY name;

-- Exit psql
\q
```

---

## 6. View Logs

### In Docker
```bash
# Show all logs
docker-compose logs -f

# Show only backend logs
docker-compose logs -f backend

# Show only specific service
docker-compose logs -f postgres
```

### What to Look For
- `[CRAWL]` logs from crawler
- `[API]` logs from endpoints
- `[DB]` logs from database operations

---

## 7. Stop Everything

```bash
docker-compose down
```

---

## Common Issues & Fixes

### "Connection refused" error
**Problem:** Backend can't connect to database
**Fix:** 
```bash
docker-compose down
docker-compose up --build
```

### "No categories fetched"
**Problem:** Crawler couldn't find categories on metruyenchu
**Reason:** Website structure might have changed
**Fix:** Check crawler selectors in `backend/app/services/crawler.py`

### "Timeout fetching categories"
**Problem:** Network timeout or site is blocking requests
**Fix:** 
- Check internet connection
- Try manually visiting https://metruyenchu.com
- Increase timeout in crawler (change 15.0 to 30.0)

### "Admin user already exists"
**Problem:** First run already created admin user
**Solution:** This is normal! Use credentials:
- Email: `admin@example.com`
- Password: `admin123456`

---

## Testing Checklist

- [ ] All services started (postgres, redis, backend, frontend)
- [ ] Backend logs show "API ready"
- [ ] Can access http://localhost:8000/docs
- [ ] Can call `/api/categories/fetch` and get response
- [ ] Can call `/api/categories` and see list
- [ ] Can connect to PostgreSQL with psql
- [ ] Categories table has data: `SELECT COUNT(*) FROM categories;`

---

## Next Steps

After verifying everything works:

1. **Implement Stories feature** (same pattern as Categories)
2. **Implement Frontend** (Categories page with fetch button)
3. **Implement Jobs** (progress tracking for crawls)

---

## Files to Know

```
├── docker-compose.yml      ← Start everything here
├── backend/
│   ├── app/
│   │   ├── main.py         ← FastAPI app
│   │   ├── services/
│   │   │   └── crawler.py  ← Web scraper
│   │   └── routes/
│   │       └── categories.py ← API endpoint
│   └── requirements.txt    ← Python dependencies
├── frontend/               ← NextJS app (not implemented yet)
├── QUICK_START.md         ← This file
├── VERIFY_DATA.md         ← SQL query examples
└── TESTING.md             ← Detailed test guide
```

---

## Helpful Commands

```bash
# Start everything
docker-compose up

# Start only backend
docker-compose up backend

# Rebuild and start
docker-compose up --build

# Stop everything
docker-compose down

# Stop and remove volumes (full clean)
docker-compose down -v

# View logs
docker-compose logs -f

# Access PostgreSQL
docker exec -it crawl_truyen_postgres psql -U crawl_user -d crawl_truyen

# Run Python tests
cd backend && python test_crawler.py

# Check services status
docker-compose ps
```

Ready! Start with: `docker-compose up` 🚀
