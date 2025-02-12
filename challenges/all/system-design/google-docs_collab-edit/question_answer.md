# Google Docs Collaborative Editing System Design

## 1. System Requirements

### **Functional Requirements:**
1. **Add and Edit Documents**  
   - Users can create, update, and delete documents.
   - Multiple users can collaborate on the same document in real-time.
   
2. **Persist Document State Safely**  
   - Ensure document changes are saved securely.
   - Support concurrent edits with a shared state.
   - Maintain version history for rollback purposes.
   
### **Non-Functional Requirements:**
- **Scalability:** Must handle a large number of concurrent users.
- **Consistency:** Ensure eventual consistency in distributed environments.
- **Low Latency:** Real-time collaboration must have minimal delay.
- **Availability:** Ensure uptime and quick recovery from failures.
- **Security:** Ensure document access is authorized and controlled.

## 2. System Architecture

### **2.1 Components Overview**
- **Clients:** Desktop & mobile clients allow users to edit documents.
- **Load Balancer:** Distributes traffic across document servers.
- **Authentication Server:** Validates users before allowing access.
- **Cache:** Stores recent document versions for quick retrieval.
- **Document Service:** Manages document storage and retrieval.
- **Versioning Service:** Maintains version history of documents.
- **Message Queue:** Ensures ordered, reliable, and asynchronous updates.
- **NoSQL Database:** Stores document states and versions.

### **2.2 Data Flow & Workflow**
#### **Document Editing Process**
1. **User Authentication:** Clients validate their identity via the authentication server.
2. **Load Balancing:** Requests are distributed to the appropriate document service.
3. **Fetching Documents:**
   - If available, documents are served from cache.
   - If not, the request goes to the NoSQL database.
4. **Editing and Updating:**
   - User edits are sent via the message queue.
   - Updates are applied in the document service.
   - Ordered writes ensure consistency via the versioning service.
   - Changes are persisted to the NoSQL database.

#### **Version Control Process**
1. **Ordered Writes:** Updates are queued in sequence.
2. **Version Storage:** The versioning service maintains past document versions.
3. **Persistence:** Updates are stored in the NoSQL database.
4. **Retrieval:** Users can retrieve past versions if necessary.

### **2.3 System Diagram**
*(Refer to the attached architecture images for detailed component interactions.)*

---

## 3. Database Schema & Queries

### **Database Schema**

```sql
-- Table: Users
CREATE TABLE Users (
    id UUID PRIMARY KEY,
    lname VARCHAR(100),
    fname VARCHAR(100),
    email VARCHAR(255) UNIQUE,
    registered_at TIMESTAMP DEFAULT NOW()
);

-- Table: Documents
CREATE TABLE Documents (
    document_id UUID PRIMARY KEY,
    title VARCHAR(255),
    content TEXT,
    author_id UUID REFERENCES Users(id),
    is_shared BOOLEAN DEFAULT FALSE,
    shared_with UUID[] -- List of user IDs who have access
);

-- Table: Document Edits
CREATE TABLE Document_Edits (
    edit_id UUID PRIMARY KEY,
    document_id UUID REFERENCES Documents(document_id),
    user_id UUID REFERENCES Users(id),
    timestamp TIMESTAMP DEFAULT NOW(),
    changes JSONB -- Store changes as JSON
);
```

### **Database Queries**

#### **1. Find all viewable documents for a user**
```sql
SELECT * FROM Documents
WHERE author_id = :user_id
   OR :user_id = ANY(shared_with);
```
*Explanation:* Retrieves all documents where the user is either the owner (author_id) or has shared access (shared_with).

#### **2. Retrieve document version history**
```sql
SELECT * FROM Document_Edits
WHERE document_id = :doc_id
ORDER BY timestamp DESC;
```
*Explanation:* Fetches all previous changes for a given document, ordered by most recent edits.

#### **3. Insert a new document edit**
```sql
INSERT INTO Document_Edits (edit_id, document_id, user_id, changes)
VALUES (:edit_id, :document_id, :user_id, :changes);
```
*Explanation:* Logs a new edit made by a user on a document.

#### **4. Retrieve all users who contributed to a document**
```sql
SELECT DISTINCT u.id, u.fname, u.lname, u.email
FROM Users u
JOIN Document_Edits de ON u.id = de.user_id
WHERE de.document_id = :doc_id;
```
*Explanation:* Lists all users who have edited a specific document.

---

## 4. Justification & Explanation

### **Why NoSQL?**
- **Scalability:** NoSQL databases like Google BigTable handle high traffic efficiently.
- **Flexible Schema:** Documents and edits have dynamic structures, making NoSQL suitable.
- **Fast Read/Writes:** NoSQL optimizes for high-speed read/write operations in real-time.

### **Why Message Queue?**
- **Reliability:** Ensures document edits are processed in order.
- **Decoupling:** Allows asynchronous document updates without blocking user interactions.

### **Why Versioning Service?**
- **Auditability:** Users can track changes.
- **Rollback:** Allows reverting to previous versions in case of errors.

### **Why Cache?**
- **Performance Boost:** Reduces database load by serving frequent requests from cache.
- **Low Latency:** Improves document retrieval speed.

---

## 5. Conclusion
This system design ensures:
1. **Efficient real-time collaboration** by using cache and NoSQL.
2. **Safe document state persistence** via version control and message queues.
3. **Scalability** by leveraging distributed databases and load balancing.

This architecture aligns with Google Docs’ real-world collaborative editing model.


