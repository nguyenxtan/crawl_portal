# Testing Guide - Categories API

## Prerequisites

Ensure the backend is running:
```bash
docker-compose up backend
```

Wait for message: `✓ API ready at http://0.0.0.0:8000`

## Test 1: Check API Health

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status": "ok"}
```

## Test 2: Admin Login

```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "admin123456"
  }'
```

Expected response:
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

Save the token for next tests: `export TOKEN="<your-token>"`

## Test 3: Get Categories (Should Be Empty Initially)

```bash
curl http://localhost:8000/api/categories
```

Expected response:
```json
[]
```

## Test 4: Fetch Categories from metruyenchu

```bash
curl -X POST http://localhost:8000/api/categories/fetch \
  -H "Content-Type: application/json"
```

Expected response:
```json
{
  "status": "success",
  "message": "Fetched and saved N categories",
  "count": 15,
  "new_count": 15
}
```

**Note:** First run creates new categories. Subsequent runs will show `new_count: 0` if all categories exist.

## Test 5: Get Categories (Now Populated)

```bash
curl http://localhost:8000/api/categories
```

Expected response:
```json
[
  {
    "id": 1,
    "name": "Tiên Hiệp",
    "slug": "tien-hiep"
  },
  {
    "id": 2,
    "name": "Kiếm Hiệp",
    "slug": "kiem-hiep"
  },
  ...
]
```

## Test 6: Swagger UI

Open in browser: http://localhost:8000/docs

You can:
- View all endpoints with descriptions
- Try endpoints directly from UI
- See request/response examples

## Test 7: Alternative - Run Tests with Docker

```bash
# Build backend
docker build -t crawl_backend ./backend

# Run test
docker run --rm \
  --network crawl_network \
  -e DATABASE_URL="postgresql://crawl_user:crawl_password@postgres:5432/crawl_truyen" \
  crawl_backend \
  python test_crawler.py
```

## Troubleshooting

### Database Connection Error
```
Error: psycopg2.OperationalError: could not connect to server
```
Solution: Ensure PostgreSQL is running: `docker-compose up postgres`

### Timeout Fetching Categories
```
Error fetching categories: [Errno 110] Connection timed out
```
Solution: 
- Check internet connection
- Metruyenchu might be blocking requests. Site structure may have changed.
- Update selectors in `backend/app/services/crawler.py`

### Admin user already exists
If you see this message, admin was already created. Credentials are:
- Email: `admin@example.com`
- Password: `admin123456`

## Next Steps

1. Categories fetching is working ✓
2. Next: Implement Stories fetching (same pattern)
3. Then: Test full workflow from frontend
