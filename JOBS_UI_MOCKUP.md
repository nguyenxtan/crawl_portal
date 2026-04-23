# Jobs Page - UI Mockup

## Jobs Page Layout

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                                                                                 │
│  Công việc Crawl                                                                │
│  ═══════════════════════════════════════════════════════════════════════════  │
│                                                                                 │
│  ┌────────────────────────────────────────────────────────────────────────┐   │
│  │  Công việc #1                                    ✅ Hoàn thành          │   │
│  │  2024-04-23 11:00:00                                                  │   │
│  ├────────────────────────────────────────────────────────────────────────┤   │
│  │  Đã xử lý: 5/5                                    Tiến độ: 100%         │   │
│  │  ██████████████████████████████ 100%                                  │   │
│  ├────────────────────────────────────────────────────────────────────────┤   │
│  │  Hoàn thành lúc: 2024-04-23 11:00:05                                 │   │
│  └────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
│  ┌────────────────────────────────────────────────────────────────────────┐   │
│  │  Công việc #2                                    🔵 Đang chạy           │   │
│  │  2024-04-23 11:01:00                                                  │   │
│  ├────────────────────────────────────────────────────────────────────────┤   │
│  │  Đã xử lý: 3/10                                   Tiến độ: 30%         │   │
│  │  ██████░░░░░░░░░░░░░░░░░░░░░░░░░ 30%                                │   │
│  ├────────────────────────────────────────────────────────────────────────┤   │
│  │  ┌──────────────────────────────────────────────────────────────────┐  │   │
│  │  │  Đang crawl:                                                     │  │   │
│  │  │  Tiên Nghịch                                                    │  │   │
│  │  └──────────────────────────────────────────────────────────────────┘  │   │
│  ├────────────────────────────────────────────────────────────────────────┤   │
│  │  Lịch sử xử lý (3 truyện gần nhất)                                  │   │
│  │  ┌────────────────────────────────────────────────────────────────┐  │   │
│  │  │ #  │ Tên truyện                      │ Category               │  │   │
│  │  ├────┼────────────────────────────────┼──────────────────────┤  │   │
│  │  │ 1  │ Võ Luyện Đỉnh Phong           │ 1                    │  │   │
│  │  │ 2  │ Đấu Phá Thương Khung          │ 1                    │  │   │
│  │  │ 3  │ Tiên Nghịch                   │ 1                    │  │   │
│  │  └────────────────────────────────────────────────────────────────┘  │   │
│  └────────────────────────────────────────────────────────────────────────┘   │
│                                                                                 │
└─────────────────────────────────────────────────────────────────────────────────┘
```

---

## Status Badges

### Running Job
```
🔵 Đang chạy
(Blue background)
```

### Completed Job
```
✅ Hoàn thành
(Green background)
```

### Failed Job
```
❌ Thất bại
(Red background)
```

### Pending Job
```
⏳ Chờ xử lý
(Yellow background)
```

---

## Progress Bar States

### 0% Progress
```
Progress: ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ 0%
```

### 25% Progress
```
Progress: ████░░░░░░░░░░░░░░░░░░░░░░░░░░░ 25%
```

### 50% Progress
```
Progress: ████████████░░░░░░░░░░░░░░░░░░░░ 50%
```

### 75% Progress
```
Progress: ██████████████████░░░░░░░░░░░░░░ 75%
```

### 100% Progress
```
Progress: ████████████████████████████████ 100%
```

---

## Logs Table Scrolling

```
Max height: 192px (auto-scroll when >10 items)

┌──────────────────────────────────────────────┐
│ #  │ Tên truyện                │ Category    │
├────┼───────────────────────────┼─────────────┤
│ 1  │ Võ Luyện Đỉnh Phong       │ 1           │
│ 2  │ Đấu Phá Thương Khung      │ 1           │
│ 3  │ Tiên Nghịch               │ 1           │
│ 4  │ Kiếp Dị Nhân              │ 1           │
│ 5  │ Anh Hùng Liên Minh        │ 1           │
│ 6  │ Xuyên Không Xã Hội        │ 1           │
│ 7  │ Công Thủ Thế Giới         │ 1           │
│ 8  │ Một Kiếp Hương Lưu        │ 1           │
│ 9  │ Tiên Tài Dị Sở            │ 1           │
│ 10 │ Kiếm Tiên Tìm Kiếm        │ 1           │
│    │ ↓ (scroll down)            │             │
└──────────────────────────────────────────────┘
```

---

## Current Item Display

### When Running
```
┌─────────────────────────────────────┐
│ 🔶 Đang crawl:                      │
│ Võ Luyện Đỉnh Phong                 │
└─────────────────────────────────────┘
```

### When Completed
```
(No current item display - section hidden)
```

---

## Error Display

### Job Failed
```
┌─────────────────────────────────────┐
│ ❌ Lỗi:                             │
│ Connection timeout while crawling   │
│ URL: https://metruyenchu.com/...   │
└─────────────────────────────────────┘
```

---

## Multiple Jobs Display

When multiple jobs exist, they stack vertically:

```
Job #1 ✅ Done
├─ 5/5 items (100%)
└─ Last updated: 11:00:05

Job #2 🔵 Running
├─ 3/10 items (30%)
├─ Current: Tiên Nghịch
└─ Last updated: 11:01:02

Job #3 ⏳ Pending
├─ 0/10 items (0%)
└─ Last updated: 11:02:00
```

---

## Auto-Refresh Animation

Every 1 second:
```
Second 1:
Progress: 10%
Đã xử lý: 1/10
Đang crawl: Võ Luyện Đỉnh Phong

Second 2:
Progress: 20% ← Updated
Đã xử lý: 2/10 ← Updated
Đang crawl: Đấu Phá Thương Khung ← Updated

Second 3:
Progress: 30% ← Updated
Đã xử lý: 3/10 ← Updated
Đang crawl: Tiên Nghịch ← Updated
```

---

## Responsive Layouts

### Desktop (>1024px)
```
┌──────────────────────────────────────────────┐
│ Sidebar │ Công việc Crawl                    │
│         │                                    │
│         │ [Job Card]                         │
│         │ [Job Card]                         │
│         │ [Job Card]                         │
└──────────────────────────────────────────────┘
```

### Tablet (768px - 1024px)
```
┌──────────────────┐
│ Sidebar          │
│ Công việc Crawl  │
│ [Job Card]       │
│ [Job Card]       │
└──────────────────┘
```

### Mobile (<768px)
```
┌──────────────────┐
│ [Menu]           │
│ Công việc Crawl  │
│ [Job Card]       │
│ [Job Card]       │
└──────────────────┘
```

---

## Color Reference

```
Orange (#FF8C00):        Progress bar, current item box
White (#FFFFFF):         Background, cards
Gray (#6B7280):          Text, borders
Green (#10B981):         Status done badge
Blue (#3B82F6):          Status running badge
Red (#EF4444):           Status failed, errors
Yellow (#EABB00):        Status pending badge
```

---

## Summary

✨ Clean, modern interface  
✨ Real-time updates  
✨ Easy to monitor progress  
✨ Vietnamese text  
✨ Responsive design  
✨ Color-coded status  

**No database checking needed - everything on the page!**
