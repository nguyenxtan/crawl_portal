# Quản lý Crawl Truyện

Web application for managing and crawling Vietnamese novel/story data from metruyenchu with user-controlled selection and progress tracking.

## 🎯 Features

✅ **Categories Management**
- Crawl categories from metruyenchu
- View all categories
- Select multiple categories

✅ **Stories Management**
- Fetch stories by category (with pagination)
- Select/deselect individual stories
- View selection statistics

✅ **Crawl Jobs**
- Create crawl jobs for selected stories
- Real-time progress tracking (0-100%)
- View current story being processed
- See last 10 processed stories

✅ **User Interface**
- Vietnamese language support
- White + Orange color scheme
- Clean, responsive design
- Auto-refreshing jobs dashboard

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Frontend | Next.js 14, React 18, TailwindCSS, TypeScript |
| Backend | FastAPI, Python 3.11 |
| Database | PostgreSQL 15 |
| Cache/Queue | Redis 7 |
| Deployment | Docker Compose |

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose installed
- (Optional: Node.js 18+, Python 3.11+ for local development)

### 1. Run Everything with Docker

```bash
docker-compose up
```

Services will start on:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **Database**: PostgreSQL (port 5432)
- **Cache**: Redis (port 6379)

### 2. Login with Test Credentials

- **Email**: `admin@example.com`
- **Password**: `admin123456`

### 3. Start Using

1. Go to **Thể loại** (Categories) → Click "Tải thể loại" to fetch
2. Go to **Truyện** (Stories) → Fetch stories by category
3. Select stories using checkboxes
4. Go to **Công việc** (Jobs) → Start crawl and watch progress

## 📁 Project Structure

```
crawl-truyen/
├── frontend/                 # Next.js Frontend
│   ├── app/
│   │   ├── page.tsx         # Login page
│   │   ├── categories/      # Categories page
│   │   ├── stories/         # Stories page
│   │   └── jobs/            # Jobs page
│   ├── components/
│   │   └── Sidebar.tsx      # Navigation sidebar
│   ├── package.json
│   └── tailwind.config.js
│
├── backend/                  # FastAPI Backend
│   ├── app/
│   │   ├── models/          # Database models (User, Category, Story, Job)
│   │   ├── routes/          # API endpoints (auth, categories, stories, jobs)
│   │   ├── services/        # Business logic (crawler, job manager)
│   │   ├── database.py      # Database connection
│   │   ├── config.py        # Configuration
│   │   ├── main.py          # FastAPI app
│   │   └── init_db.py       # Database initialization
│   ├── requirements.txt
│   ├── Dockerfile
│   └── test_*.py            # Test scripts
│
├── docker-compose.yml        # Docker configuration
├── README.md                 # This file
└── .gitignore              # Git ignore rules
```

## 📚 API Endpoints

### Authentication
- `POST /api/auth/login` - Login with email/password
- `POST /api/auth/register` - Register new account

### Categories
- `GET /api/categories` - List all categories
- `POST /api/categories/fetch` - Crawl and fetch categories from source

### Stories
- `GET /api/stories` - Get all stories (with filters)
- `GET /api/stories/category/{id}` - Get stories by category
- `GET /api/stories/{id}` - Get single story
- `POST /api/stories/fetch` - Fetch stories for category
- `POST /api/stories/select` - Mark stories as selected
- `POST /api/stories/deselect` - Unmark selected stories
- `POST /api/stories/clear-selection` - Clear all selections
- `GET /api/stories/selection/count` - Get selection statistics

### Jobs
- `GET /api/jobs` - List all jobs with progress
- `GET /api/jobs/{id}` - Get specific job details
- `GET /api/jobs/stats` - Get job statistics
- `POST /api/crawl/start` - Start crawl job for selected stories

## 🔧 Development

### Run Backend Locally

```bash
cd backend
pip install -r requirements.txt
export DATABASE_URL=postgresql://crawl_user:crawl_password@localhost:5432/crawl_truyen
export REDIS_URL=redis://localhost:6379
uvicorn app.main:app --reload --port 8000
```

### Run Frontend Locally

```bash
cd frontend
npm install
npm run dev
# Open http://localhost:3000
```

### Run Tests

```bash
cd backend
python test_crawler.py          # Test web scraper
python test_stories.py          # Test stories crawler
python test_selection.py        # Test selection API
python test_crawl_job.py        # Test job creation
```

## 📖 Documentation

- **QUICK_START.md** - Quick reference guide
- **STEP_4_5_6_SUMMARY.md** - Categories backend details
- **STORIES_BACKEND.md** - Stories API documentation
- **STORIES_EXAMPLES.md** - Example API requests/responses
- **SELECTION_FEATURE.md** - Story selection feature
- **SELECTION_EXAMPLES.md** - Selection API examples
- **CRAWL_JOB_FEATURE.md** - Job tracking system
- **CRAWL_JOB_EXAMPLES.md** - Job API examples
- **JOBS_UI_GUIDE.md** - Jobs UI documentation
- **JOBS_TESTING_GUIDE.md** - Testing instructions
- **VERIFY_DATA.md** - Database verification queries

## 🔑 Default Credentials

```
Email:    admin@example.com
Password: admin123456
```

**⚠️ Change these for production!**

## ⚙️ Configuration

### Environment Variables

See `.env.example`:

```env
# Database
DATABASE_URL=postgresql://user:password@host:5432/dbname

# Redis
REDIS_URL=redis://host:6379

# JWT
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Docker Compose

Default credentials in `docker-compose.yml`:
- PostgreSQL user: `crawl_user` / `crawl_password`
- Database: `crawl_truyen`

**⚠️ Change for production!**

## 🐛 Troubleshooting

**Can't connect to database?**
```bash
docker-compose down -v  # Remove volumes
docker-compose up       # Start fresh
```

**Port already in use?**
```bash
# Change ports in docker-compose.yml or:
docker-compose down
lsof -i :3000  # Find process on port 3000
```

**API unreachable from frontend?**
- Check backend is running: `curl http://localhost:8000/health`
- Check CORS settings in backend

## 📝 License

MIT

## 👤 Author

Nguyễn Tấn (tannx)

## 🙏 Contributing

Contributions welcome! Please ensure:
- Code follows existing style
- All tests pass
- Database migrations are provided
- Documentation updated
