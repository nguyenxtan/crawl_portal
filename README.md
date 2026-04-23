# Quản lý Crawl Truyện

Web application for managing story crawling from metruyenchu.

## Tech Stack

- **Frontend**: Next.js 14 + TailwindCSS + shadcn
- **Backend**: FastAPI
- **Database**: PostgreSQL
- **Cache/Queue**: Redis
- **Deployment**: Docker Compose

## Quick Start

### Prerequisites

- Docker & Docker Compose
- (or: Node.js 18+, Python 3.11+, PostgreSQL 15+, Redis 7+)

### Run with Docker

```bash
docker-compose up
```

This command will:
- Start PostgreSQL database
- Start Redis cache
- Start FastAPI backend (http://localhost:8000)
- Start Next.js frontend (http://localhost:3000)

### Run Locally (Development)

**Backend:**
```bash
cd backend
pip install -r requirements.txt
DATABASE_URL=postgresql://user:password@localhost:5432/crawl_truyen uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## Project Structure

```
├── frontend/           # Next.js app
│   ├── app/           # App router pages
│   ├── components/    # React components
│   └── lib/          # Utilities
├── backend/          # FastAPI app
│   ├── app/
│   │   ├── models/   # SQLAlchemy models
│   │   ├── routes/   # API endpoints
│   │   └── services/ # Business logic
│   └── requirements.txt
└── docker-compose.yml
```

## Features

- [ ] Login (email/password)
- [ ] Categories (fetch & select)
- [ ] Stories (fetch & select by category)
- [ ] Jobs (crawl progress tracking)

## API Endpoints

- `POST /api/auth/login` - User login
- `POST /api/auth/register` - User registration
- `GET /api/categories` - List categories
- `POST /api/categories/fetch` - Fetch categories from source
- `GET /api/stories/category/{id}` - List stories by category
- `POST /api/stories/fetch/{id}` - Fetch stories for category
- `GET /api/jobs` - List all jobs
- `GET /api/jobs/{id}` - Get job details

## Default Credentials

For testing, use:
- Email: `test@example.com`
- Password: `password123`

## Notes

- Change `SECRET_KEY` in `.env` for production
- Database credentials in `docker-compose.yml` should be changed for production
