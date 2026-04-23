# Jobs UI - Enhanced Crawl Tracking

## Overview

Enhanced Jobs page displays real-time crawl progress with detailed verification information.

**Features:**
- ✅ Live progress tracking (0-100%)
- ✅ Current item being processed
- ✅ Last 10 processed stories log
- ✅ Auto-refresh every 1 second
- ✅ Vietnamese UI
- ✅ White + Orange colors
- ✅ No manual database checking needed

---

## UI Components

### 1. Job Card

Each job displays in a card with:
- **Header**: Job ID #, Status badge, Created timestamp
- **Progress Section**: Items processed, percentage
- **Progress Bar**: Visual 0-100% indicator
- **Current Item**: Story currently being crawled
- **Logs Table**: Last 10 processed stories
- **Completion Info**: When job finished

---

### 2. Status Badges

Color-coded status display:

| Status | Vietnamese | Color | Background |
|--------|-----------|-------|------------|
| done | Hoàn thành | Green | bg-green-100 |
| running | Đang chạy | Blue | bg-blue-100 |
| failed | Thất bại | Red | bg-red-100 |
| pending | Chờ xử lý | Yellow | bg-yellow-100 |

---

### 3. Progress Display

Shows:
- **Processed Items**: "Đã xử lý: 5/10"
- **Progress Percentage**: "Tiến độ: 50%"
- **Progress Bar**: Visual gradient bar

Example:
```
Đã xử lý: 5/10
Tiến độ: 50%
████████░░░░░░░░░░░░ (50%)
```

---

### 4. Current Item Section

Orange-highlighted box showing story currently being processed:

```
Đang crawl:
Võ Luyện Đỉnh Phong
```

Updates in real-time every second.

---

### 5. Logs Table

Scrollable table showing last 10 processed stories:

| # | Tên truyện | Category |
|---|------------|----------|
| 1 | Võ Luyện Đỉnh Phong | 1 |
| 2 | Đấu Phá Thương Khung | 1 |
| 3 | Tiên Nghịch | 1 |
| 4 | Kiếp Dị Nhân | 1 |
| 5 | Anh Hùng Liên Minh | 1 |

**Features:**
- Scrollable (max height 192px)
- Alternating row colors (white/gray)
- Hover highlight (orange)
- Story title truncated if too long
- Category ID in right column

---

## API Response

### GET /api/jobs

**Response includes:**
```json
{
  "id": 1,
  "type": "story",
  "status": "running",
  "progress": 50.0,
  "total_items": 10,
  "processed_items": 5,
  "current_item": "Võ Luyện Đỉnh Phong",
  "logs_json": "[{\"idx\": 1, \"title\": \"...\", \"category_id\": 1, \"url\": \"...\"}]",
  "error_message": null,
  "created_at": "2024-04-23T11:00:00.123456",
  "updated_at": "2024-04-23T11:00:02.234567",
  "completed_at": null
}
```

**Fields:**
- `current_item` - Story title being processed
- `logs_json` - JSON array of last 10 processed stories
- `progress` - 0-100 percentage
- `processed_items` / `total_items` - Items count

---

## Usage Workflow

### 1. Navigate to Jobs Page

```
Sidebar: ⚙️ Công việc
URL: http://localhost:3000/jobs
```

### 2. See Running Job

When a crawl is running, you'll see:
- Job card with status "Đang chạy" (blue)
- Real-time progress bar updating
- Current story title in orange box
- Logs table filling up as stories are processed

### 3. Watch Live Progress

Progress updates every 1 second:
```
10:00:00 - Đã xử lý: 1/10 (10%)
10:00:01 - Đã xử lý: 2/10 (20%)
10:00:02 - Đã xử lý: 3/10 (30%)
...
10:00:10 - Đã xử lý: 10/10 (100%) ✓
```

### 4. View Logs

As job progresses, last 10 stories appear in logs table:
```
# | Tên truyện | Category
1 | Võ Luyện Đỉnh Phong | 1
2 | Đấu Phá Thương Khung | 1
3 | Tiên Nghịch | 1
...
```

### 5. Job Completes

When done:
- Status changes to "Hoàn thành" (green)
- Progress shows "100%"
- Current item clears
- Completion timestamp appears

---

## Auto-Refresh Behavior

**Auto-refresh every 1 second:**
- Job status
- Progress percentage
- Current item
- Logs table
- Completion info

**No manual refresh needed** - just watch the page!

---

## Example: Complete Job Lifecycle

### Job Starts
```
Status: ⏳ Chờ xử lý
Progress: 0%
Đã xử lý: 0/5
```

### Job Running
```
Status: 🔵 Đang chạy
Progress: ▓▓▓░░░░░░░ 30%
Đã xử lý: 3/5
Đang crawl: Tiên Nghịch

Lịch sử xử lý (3 truyện gần nhất)
# | Tên truyện | Category
1 | Võ Luyện Đỉnh Phong | 1
2 | Đấu Phá Thương Khung | 1
3 | Tiên Nghịch | 1
```

### Job Done
```
Status: ✅ Hoàn thành
Progress: ██████████ 100%
Đã xử lý: 5/5
Hoàn thành lúc: 2024-04-23 11:00:10

Lịch sử xử lý (5 truyện gần nhất)
# | Tên truyện | Category
1 | Võ Luyện Đỉnh Phong | 1
2 | Đấu Phá Thương Khung | 1
3 | Tiên Nghịch | 1
4 | Kiếp Dị Nhân | 1
5 | Anh Hùng Liên Minh | 1
```

---

## Database Tracking

For verification, backend tracks:

**Job Model:**
- `current_item` - Current story being processed
- `logs_json` - JSON array of last 10 stories
- `progress` - 0-100%
- `processed_items` - Count of items done
- `total_items` - Total count
- `status` - pending, running, done, failed
- `updated_at` - Last update timestamp

**Example logs_json:**
```json
[
  {
    "idx": 1,
    "title": "Võ Luyện Đỉnh Phong",
    "category_id": 1,
    "url": "https://metruyenchu.com/story/vo-luyen-dinh-phong"
  },
  {
    "idx": 2,
    "title": "Đấu Phá Thương Khung",
    "category_id": 1,
    "url": "https://metruyenchu.com/story/dau-pha-thuong-khung"
  }
]
```

---

## Responsive Design

Works on:
- ✅ Desktop (full width)
- ✅ Tablet (adjusted padding)
- ✅ Mobile (responsive layout)

**Sidebar**: Visible on desktop, collapsible on mobile

---

## Performance

**Auto-refresh rate:** 1 second (every 1000ms)
**API calls:** 1 per second per open Jobs page
**Database updates:** Real-time as job processes

**Optimized for:**
- Single-digit ms latency
- Minimal server load
- Smooth animations

---

## Error Handling

### Job Failed

If job encounters error:
```
Status: ❌ Thất bại
Error message shown in red box
```

### Connection Lost

If API unreachable:
- Page still displays last known state
- Auto-refresh pauses
- Shows loading indicator

---

## Vietnamese UI Text

| English | Vietnamese |
|---------|-----------|
| Job | Công việc |
| Status | Trạng thái |
| Progress | Tiến độ |
| Processed | Đã xử lý |
| Crawling | Đang crawl |
| History | Lịch sử |
| Story Name | Tên truyện |
| Category | Category |
| Completed | Hoàn thành |
| Running | Đang chạy |
| Failed | Thất bại |
| Pending | Chờ xử lý |

---

## Color Scheme

**Orange (#FF8C00):**
- Current item box
- Progress bar
- Hover effects
- Accent text

**White (#FFFFFF):**
- Background
- Card surfaces
- Text background

**Gray (#6B7280):**
- Secondary text
- Borders
- Inactive elements

**Green (#10B981):** Status done
**Blue (#3B82F6):** Status running
**Red (#EF4444):** Status/errors failed
**Yellow (#EABB00):** Status pending

---

## Summary

✅ Real-time job progress display  
✅ Current item tracking  
✅ Last 10 stories log  
✅ Auto-refresh every 1 second  
✅ Vietnamese UI  
✅ No database checking needed  

**User doesn't need to check database - everything visible on page!** 🎉
