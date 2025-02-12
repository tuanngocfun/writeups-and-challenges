# **Cab Aggregator (Uber-like) - System Design Analysis**

## **1. Requirements Analysis**

### **Requirement 1: Real-time Driver to Rider Matching**
- Users should be able to book a cab and expect responses in real-time.
- The system should efficiently match riders with nearby drivers.
- **Solution**: Using **Cache** for fast retrieval of driver locations.

### **Requirement 2: Real-time Location Updates and Chat**
- Drivers need to continuously update their locations asynchronously.
- The system should support **real-time chat** between riders and drivers.
- **Solution**: **Connection Gateway** for persistent WebSocket connections.

## **2. System Design Overview**

The architecture is microservices-based, with distributed components handling specific functionalities. Below is a breakdown:

### **📌 Ride Request Processing Flow**
1. **Mobile Client** sends a match request.
2. **Load Balancer** distributes the request.
3. **Matching Service** finds the best driver.
4. **Cache** stores active driver locations for quick lookup.
5. **Graph Service** computes the nearest drivers.
6. **Message Queue** dispatches trip updates to downstream services.
7. **Metrics Engine** records analytics in **Time-Series Database**.

### **📌 Location Update & Chat Flow**
1. **Mobile Client** updates driver location.
2. **Connection Gateway** manages real-time updates.
3. **Graph Service** stores location updates.
4. **Chat Service** handles driver-passenger communication.
5. **Graph Database** maintains driver locations efficiently.

## **3. Database Schema**

### **🚕 DRIVERS (Stores driver details)**
```sql
CREATE TABLE DRIVERS (
    driver_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(15) UNIQUE NOT NULL,
    location POINT,
    status VARCHAR(20) CHECK (status IN ('available', 'busy'))
);
```
- **Indexed for location-based queries** to find nearby drivers.

### **🛣️ RIDERS (Stores rider details)**
```sql
CREATE TABLE RIDERS (
    rider_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone_number VARCHAR(15) UNIQUE NOT NULL
);
```

### **📌 TRIPS (Stores trip details)**
```sql
CREATE TABLE TRIPS (
    trip_id SERIAL PRIMARY KEY,
    rider_id INT REFERENCES RIDERS(rider_id),
    driver_id INT REFERENCES DRIVERS(driver_id),
    start_location POINT,
    end_location POINT,
    status VARCHAR(20) CHECK (status IN ('requested', 'accepted', 'completed', 'cancelled')),
    created_at TIMESTAMP DEFAULT NOW()
);
```
- **Tracks trip lifecycle from request to completion.**

### **📡 LOCATION_UPDATES (Stores real-time driver location updates)**
```sql
CREATE TABLE LOCATION_UPDATES (
    driver_id INT REFERENCES DRIVERS(driver_id),
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    timestamp TIMESTAMP DEFAULT NOW(),
    PRIMARY KEY (driver_id, timestamp)
);
```
- **Provides historical location tracking for drivers.**

### **💬 CHAT_MESSAGES (Handles driver-rider communication)**
```sql
CREATE TABLE CHAT_MESSAGES (
    message_id SERIAL PRIMARY KEY,
    sender_id INT,
    receiver_id INT,
    trip_id INT REFERENCES TRIPS(trip_id),
    message TEXT NOT NULL,
    sent_at TIMESTAMP DEFAULT NOW()
);
```
- **Supports real-time messaging between drivers and riders.**

## **4. Indexing Strategy**

### **Index for Driver Location Queries**
```sql
CREATE INDEX idx_driver_location ON DRIVERS USING GIST (location);
```
- **Optimized for geospatial queries to find the nearest drivers.**

### **Index for Trip Status Queries**
```sql
CREATE INDEX idx_trip_status ON TRIPS (status);
```
- **Allows quick lookup of ongoing and completed trips.**

### **Index for Real-time Location Updates**
```sql
CREATE INDEX idx_location_updates ON LOCATION_UPDATES (driver_id, timestamp DESC);
```
- **Ensures fast retrieval of the latest driver location.**

## **5. Capacity Estimation**

### **Question: How many servers are required to handle 1000 concurrent requests?**

Given:
- **Processing time per request** = 10ms.
- **Max request latency** = 100ms.
- **Queue wait time** = 100ms - 10ms = 90ms.
- **Requests processed per server in 90ms** = 90ms / 10ms = 9.
- **Total requests per server** = 9 + 1 = 10.
- **Required servers** = 1000 / 10 = **100 servers**.

📌 **Conclusion:** The system needs **100 servers** to process **1000 concurrent requests** while maintaining a maximum latency of **100ms**.

---

## **6. Key Takeaways**
✅ **Cache accelerates driver lookup** → Reduces match latency.
✅ **Connection Gateway manages real-time updates** → Ensures low-latency communication.
✅ **Graph Database optimizes nearest driver queries** → Fast and scalable driver-rider matching.
✅ **PostGIS & indexing improve location-based queries** → Efficient spatial search.
✅ **Capacity estimation guides scaling strategy** → Prevents system overload.

📌 **Next Steps:** Implement sharding, failover strategies, and optimize for high traffic scenarios.


