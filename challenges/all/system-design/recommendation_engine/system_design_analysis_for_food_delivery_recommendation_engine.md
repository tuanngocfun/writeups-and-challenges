# System Design Analysis for Food Delivery Recommendation Engine

## **Requirements**

### **Requirement 1: Real-time Recommendations**

- Users must see recommendations in real-time.
- **Matching Service** fetches recommendations based on live data.
- **Cache** is used for in-memory recommendations to speed up responses.

### **Requirement 2: Data Pipeline**

- Recommendations require **data pipelines** to move user-facing data to analytical stores.
- **Message Queue** processes real-time data streams.
- **Graph Database** stores relationships between users and items.
- **Analytics Engine** pulls data and builds models.
- **Data Lake** serves as a long-term storage for big data processing.

---

## **System Design Diagram Analysis**

### **Components and Their Role:**

1. **Mobile Clients:** Users interact with the recommendation system.
2. **Load Balancer:** Ensures even distribution of recommendation requests.
3. **Matching Service:** Processes user queries and fetches recommendations.
4. **Cache:** Provides fast retrieval for frequent recommendation requests.
5. **Message Queue:** Handles real-time updates from multiple services.
6. **Graph Database:** Stores connections between users, locations, and past orders.
7. **Analytics Engine:** Analyzes data for personalized recommendations.
8. **Data Lake:** Stores large-scale processed data for ML models.

---

## **Capacity Estimation for Recommendation Engine**

### **Given Data:**

- A recommendation job runs every 30 minutes.
- Data updates range from 15 minutes to 12 hours.
- The recommendation job takes up to 2 hours to process.

### **Calculation:**

1. **Longest Possible Lag in Recommendations:**
   - Worst-case upstream data update delay: **12 hours**
   - Delay for cron job to execute: **30 minutes**
   - Time required to process recommendations: **2 hours**
   - **Total Lag = 12 hours + 30 minutes + 2 hours = 14.5 hours**

This highlights the importance of **real-time data pipelines** and **efficient batch processing** for reducing recommendation delays.

---

## **Database Design for Recommendation Engine**

### **Schema:**

```sql
CREATE TABLE users (
    id BIGINT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE orders (
    id BIGINT PRIMARY KEY,
    user_id BIGINT REFERENCES users(id),
    restaurant_id BIGINT,
    order_time TIMESTAMP,
    total_amount DECIMAL(10,2)
);

CREATE TABLE recommendations (
    id BIGINT PRIMARY KEY,
    user_id BIGINT REFERENCES users(id),
    recommended_items TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## **Query Analysis and Performance Considerations**

### **Queries and Their Role:**

1. **Fetch Recent Orders of a User:**

```sql
SELECT * FROM orders WHERE user_id = ? ORDER BY order_time DESC;
```

**Use Case:**
- Helps in retrieving past orders to generate new recommendations.
- Indexing on `user_id` and `order_time` is necessary for fast lookups.

2. **Fetch Latest Recommendations for a User:**

```sql
SELECT * FROM recommendations WHERE user_id = ? ORDER BY created_at DESC LIMIT 1;
```

**Use Case:**
- Fetches the latest personalized recommendations efficiently.
- Index on `user_id` improves retrieval speed.

3. **Fetch Popular Items from Orders:**

```sql
SELECT item_id, COUNT(*) AS order_count FROM orders GROUP BY item_id ORDER BY order_count DESC LIMIT 10;
```

**Use Case:**
- Retrieves trending food items for default recommendations.

### **Indexes for Optimization:**

```sql
CREATE INDEX idx_orders_user ON orders(user_id);
CREATE INDEX idx_recommendations_user ON recommendations(user_id);
```

**Justification:**
- Reduces lookup time for fetching order and recommendation history.
- Ensures optimal performance as data volume increases.

---

## **Conclusion**

This document provides a **system design analysis** for a **food delivery recommendation engine**. The architecture ensures **real-time recommendations, scalable data pipelines, and optimized database structures**. The system leverages **message queues, caching, analytics engines, and graph databases** for improved performance, making recommendations fast and relevant for users.


