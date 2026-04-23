FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y postgresql-client && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Make startup script executable
RUN chmod +x wait-for-db.sh

# Start with wait script and auto-reload for development
CMD ["./wait-for-db.sh", "postgres", "5432", "crawl_user", "crawl_password", "crawl_truyen", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
