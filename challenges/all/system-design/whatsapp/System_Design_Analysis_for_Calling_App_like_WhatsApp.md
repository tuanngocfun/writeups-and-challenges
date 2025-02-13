# System Design Analysis for Calling App like WhatsApp

## **Requirements**
### **Requirement 1: Ensure High Reliability of Critical Systems**
- The call state manager and payments system must be reliable.
- A **message queue** is used to accept and distribute events to interested parties to ensure system reliability.
- A **health checker** monitors system health and heartbeat signals.
- Payments must be tracked with a **payments service**.

### **Requirement 2: Users Can Call Each Other**
- Users must be able to initiate and receive calls.
- A **switch** is required to create and maintain connections over various voice protocols like SIP.
- The system must include:
  - **Network Tower** to connect calls.
  - **Matching Service** to verify users and manage call initiation.
  - **Profile Service** for user registration and verification.
  - **Message Queue** for event-driven communication.

---
## **System Design Diagram Analysis**
### **Components and their Role:**
1. **Mobile Clients:** Users initiate and receive calls.
2. **Network Tower:** Facilitates mobile connection to calls.
3. **Load Balancer:** Distributes incoming call requests efficiently.
4. **Profile Service:** Registers users and verifies their identity before call initiation.
5. **Matching Service:** Manages user matching and call setup.
6. **Message Queue:** Handles communication between services and ensures reliable event delivery.
7. **Switch:** Maintains call connections using SIP.
8. **Database:** Stores call logs and other necessary information.
9. **Payments Service:** Manages and tracks payments related to calls.
10. **Analytics Engine:** Collects and analyzes system performance and call data.

---
## **Capacity Estimation for WhatsApp-like Calling System**
**Given Data:**
- 5 billion chat messages daily (10% with attachments).
- 100 million audio calls daily (5 mins avg, 100 KBps).
- 10 million video calls daily (10 mins avg, 1 MBps).
- Storage requirement for 7 years.

**Calculation:**
1. **Daily Storage Requirement:**
   - Chat: \(5B \times 1KB = 5TB\)
   - Attachments: \(0.1 \times 5B \times 100KB = 50TB\)
   - Audio Calls: \(100M \times 5 \times 60 \times 100KB = 3PB\)
   - Video Calls: \(10M \times 10 \times 60 \times 1MB = 6PB\)
   - Total per day: \(10PB\)
2. **7-Year Storage Requirement:**
   - \(10PB \times 365 \times 7 = 2500PB = 250EB\)

This estimation shows the need for **highly scalable storage solutions**, possibly distributed across multiple data centers.

---
## **Database Design for Calling System**
### **Schema:**
```sql
CREATE TABLE users (
    id BIGINT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone_number VARCHAR(20) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE calls (
    id BIGINT PRIMARY KEY,
    caller_id BIGINT REFERENCES users(id),
    receiver_id BIGINT REFERENCES users(id),
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    status VARCHAR(50) CHECK (status IN ('completed', 'missed', 'failed')),
    call_type VARCHAR(50) CHECK (call_type IN ('audio', 'video'))
);

CREATE TABLE messages (
    id BIGINT PRIMARY KEY,
    sender_id BIGINT REFERENCES users(id),
    receiver_id BIGINT REFERENCES users(id),
    content TEXT,
    attachment_url VARCHAR(255),
    sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE payments (
    id BIGINT PRIMARY KEY,
    user_id BIGINT REFERENCES users(id),
    amount DECIMAL(10,2),
    transaction_status VARCHAR(50) CHECK (transaction_status IN ('success', 'failed', 'pending')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---
## **Query Analysis and Performance Considerations**
### **Queries and Their Role:**

1. **Fetch All Calls Made by a User:**
```sql
SELECT * FROM calls WHERE caller_id = ? OR receiver_id = ?;
```
**Use Case:**
- Helps users retrieve their call history.
- Indexing on `caller_id` and `receiver_id` is necessary for fast lookups.

2. **Fetch Unread Messages for a User:**
```sql
SELECT * FROM messages WHERE receiver_id = ? AND read_status = FALSE ORDER BY sent_at DESC;
```
**Use Case:**
- Fetches unread messages efficiently.
- Index on `receiver_id` improves retrieval speed.

3. **Fetch User Payment History:**
```sql
SELECT * FROM payments WHERE user_id = ? ORDER BY created_at DESC;
```
**Use Case:**
- Retrieves a user’s past transactions.
- Indexing on `user_id` speeds up lookups.

### **Indexes for Optimization:**
```sql
CREATE INDEX idx_calls_caller ON calls(caller_id);
CREATE INDEX idx_calls_receiver ON calls(receiver_id);
CREATE INDEX idx_messages_receiver ON messages(receiver_id);
CREATE INDEX idx_payments_user ON payments(user_id);
```
**Justification:**
- Reduces lookup time for fetching call, message, and payment history.
- Ensures optimal performance as data volume increases.

---
## **Conclusion**
This document presents a comprehensive **system design analysis** for a **WhatsApp-like calling app**. The architecture ensures **high reliability**, **scalability**, and **efficiency** in handling **real-time audio/video calls, messages, and payments**. The database design is optimized for quick queries and storage efficiency, ensuring seamless communication and transaction processing.


