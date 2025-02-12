# **Tổng hợp Câu Hỏi và Lời Giải Chi Tiết**

## **1. Capacity Estimation - Matching Requests**
### **Câu Hỏi:**
Assume the following:
- The system has at most 10k concurrent users.
- Each request is of size 1 KB.

**Question:**
How many servers are needed to connect two match requests in less than one second?

### **Lời Giải:**
- Số lượng yêu cầu tối đa: **10,000 requests**.
- Mỗi yêu cầu có kích thước **1 KB** → Tổng bộ nhớ cần dùng: **10K * 1KB = 10 MB**.
- Cấu trúc dữ liệu tìm kiếm (hashmap hoặc binary search tree) có độ phức tạp: **O(logN)**.
- Thời gian để xử lý một yêu cầu: **10K * log(10K) = 10K * 13 = 130K instructions**.
- Một máy chủ hiện đại có thể xử lý hơn **1 triệu instructions mỗi giây**, nên cần **1 - 4 servers**.

---

## **2. Capacity Estimation - Game Analysis**
### **Câu Hỏi:**
Assume the following:
- Each game has **60 moves**.
- **10,000 games** are played by top players daily.
- These games are automatically analyzed.
- Each move takes **1 second** to analyze on a single core.

**Question:**
How many cores are needed to analyze games daily?

### **Lời Giải:**
- Tổng số nước đi cần phân tích mỗi ngày: **10K * 60 = 600K moves**.
- Số nước đi cần phân tích mỗi giây: **600K / (24*60*60) ≈ 7 moves/second**.
- Một CPU hiện đại có thể xử lý 1 move mỗi giây trên một core.
- Số core cần thiết để xử lý liên tục trong ngày: **6 - 12 cores**.

---

## **3. Database Indexing - Peak Users for a Certain Duration**
### **Câu Hỏi:**
Find the number of peak concurrent users for a live stream L.
(Find the total number of users who watched a live stream L for at least X minutes.)

### **Lời Giải:**
#### **Lập chỉ mục**
Để tối ưu hóa truy vấn, tạo chỉ mục trên các cột quan trọng:
```sql
CREATE INDEX idx_video_watched_duration ON VIDEO_WATCHED_BY_USER (video_id, duration_watched, user_id);
```
#### **Truy vấn SQL:**
```sql
SELECT COUNT(DISTINCT user_id) AS peak_users
FROM VIDEO_WATCHED_BY_USER
WHERE video_id = <L>
AND duration_watched >= <X>;
```
#### **Giải thích:**
- **video_id**: Lọc theo video cụ thể.
- **duration_watched**: Lọc ra người dùng có thời gian xem tối thiểu **X** phút.
- **COUNT(DISTINCT user_id)**: Đếm số người dùng duy nhất.

Chỉ mục này giúp tối ưu hóa tốc độ truy vấn trên dữ liệu lớn.

---

## **4. Live Streaming Architecture - Ingest Live Video**
### **Câu Hỏi:**
How should the system ingest live video, transform it into different resolutions, and distribute it efficiently?

### **Lời Giải:**
**Correct Approach:**
1. **Use a Message Queue** to decouple processing steps:
   ```sql
   -- Message queue separates the ingestion logic from processing logic
   INSERT INTO message_queue (video_chunk) VALUES (<raw_video_chunk>);
   ```
2. **Store Processed Chunks in a File Server**:
   ```sql
   -- Storing processed video chunks for retrieval
   INSERT INTO file_server (video_id, resolution, format, chunk) VALUES (<video_id>, <resolution>, <format>, <processed_chunk>);
   ```
3. **Use a CDN for Video Distribution**:
   ```sql
   -- Content delivery network stores and distributes video efficiently
   INSERT INTO cdn (video_id, url) VALUES (<video_id>, <cdn_url>);
   ```

---

## **5. Live Streaming Architecture - Watch Live Video**
### **Câu Hỏi:**
How should the system handle live video playback efficiently?

### **Lời Giải:**
**Correct Components:**
- **Use a CDN** to cache and serve static video content efficiently.
- **Use an Auth Server** to validate user access.
- **Use a Load Balancer** to distribute requests across multiple servers.

#### **Truy vấn SQL** để lấy video từ CDN:
```sql
SELECT url FROM cdn WHERE video_id = <L>;
```

#### **Giải thích:**
- CDN giúp giảm tải máy chủ gốc bằng cách lưu trữ video.
- Load Balancer phân phối lưu lượng để tránh quá tải.
- Auth Server đảm bảo chỉ người dùng có quyền mới truy cập video.

---

## **Tổng Kết**
- **Matching Requests** cần **1-4 servers**.
- **Game Analysis** cần **6-12 cores**.
- **Database Indexing** cần chỉ mục trên **video_id, duration_watched, user_id**.
- **Live Video Ingestion** cần **Message Queue, File Server, CDN**.
- **Live Video Playback** cần **CDN, Auth Server, Load Balancer**.

🚀 **Các kiến trúc và tối ưu hóa trên giúp hệ thống hoạt động mượt mà và mở rộng tốt hơn!** 🚀


