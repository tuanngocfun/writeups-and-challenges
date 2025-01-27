# Problem Statement

You are tasked with processing a sequence of events to track how many times each user is mentioned.

You are given:
- An integer `numberOfUsers` representing the total number of users.
- An array `events` of shape `n x 3`, where each event can be one of two types:

### Event Types
1. **Message Event**: `["MESSAGE", "timestamp", "mentions_string"]`
   - A message was sent at `timestamp` that mentions certain users.
   - `mentions_string` can include:
     - `id<number>`: Mentions specific users.
     - `ALL`: Mentions all users (online or offline).
     - `HERE`: Mentions only the users who are currently online.

2. **Offline Event**: `["OFFLINE", "timestamp", "id"]`
   - Indicates that user `id` goes offline at `timestamp` for 60 time units.
   - The user automatically returns online at `timestamp + 60`.

**Output**:
Return an integer array `mentions`, where `mentions[i]` is the total number of times user `i` was mentioned in all `MESSAGE` events.

---

# Problem Analysis

1. **Initial Conditions**
   - All users are online initially.

2. **Event Processing Order**
   - Events must be processed in ascending order of their `timestamp`.
   - If two events share the same timestamp, prioritize `OFFLINE` events before `MESSAGE` events.

3. **Online/Offline User Management**
   - Use a set `online_users` to track currently online users.
   - Use a min-heap to manage offline users and their reactivation times.

4. **Mention Rules**
   - `ALL`: Mentions all users, regardless of their online/offline status.
   - `HERE`: Mentions only users in `online_users`.
   - `id<number>`: Mentions that specific user regardless of their status.

5. **Output**
   - Return an array where each index represents the total mentions for the corresponding user.

---

# Step-by-Step Instructions

1. **Sort Events**
   - Sort events by `timestamp` in ascending order. For events with the same `timestamp`, prioritize `OFFLINE` events over `MESSAGE` events.

2. **Initialize Data Structures**
   - `mentions`: An array of size `numberOfUsers` initialized to `0` to track mentions.
   - `online_users`: A set containing all user IDs, initialized to `{0, 1, ..., numberOfUsers - 1}`.
   - `offline_users`: A min-heap to manage reactivation times for offline users.

3. **Process Events**
   - For each event:
     1. Update the `online_users` set by reactivating any users whose offline time has expired.
     2. Handle the event based on its type:
        - **OFFLINE**: Remove the user from `online_users` and schedule their reactivation.
        - **MESSAGE**: Increment mention counts according to the `mentions_string`.

4. **Return Result**
   - After processing all events, return the `mentions` array.

---

# Pseudocode

```plaintext
def countMentionsPerUser(numberOfUsers, events):

    # Step 1: Sort events by timestamp and prioritize OFFLINE over MESSAGE
    events.sort(key=lambda x: (int(x[1]), x[0] == "MESSAGE"))

    # Step 2: Initialize data structures
    mentions = [0] * numberOfUsers
    online_users = set(range(numberOfUsers))
    offline_users = []  # Min-heap to track reactivation times

    # Step 3: Process each event
    for event in events:
        event_type, timestamp, data = event
        timestamp = int(timestamp)

        # Reactivate offline users whose time has expired
        while offline_users and offline_users[0][0] <= timestamp:
            reactivation_time, user_id = heappop(offline_users)
            online_users.add(user_id)

        if event_type == "OFFLINE":
            user_id = int(data)
            online_users.remove(user_id)
            heappush(offline_users, (timestamp + 60, user_id))

        elif event_type == "MESSAGE":
            if data == "ALL":
                for user_id in range(numberOfUsers):
                    mentions[user_id] += 1
            elif data == "HERE":
                for user_id in online_users:
                    mentions[user_id] += 1
            else:
                for token in data.split():
                    if token.startswith("id"):
                        user_id = int(token[2:])
                        mentions[user_id] += 1

    return mentions
```

---

# Explanation of Each Part

1. **Sorting Events**
   - Sorting ensures that events are processed in chronological order. If two events have the same `timestamp`, `OFFLINE` events are processed first.

2. **Initializing Data Structures**
   - `mentions`: Keeps track of how many times each user is mentioned.
   - `online_users`: Tracks the users who are currently online.
   - `offline_users`: A priority queue (min-heap) to manage when offline users return online.

3. **Processing Each Event**
   - **Reactivating Offline Users**: Before processing the current event, check the heap to reactivate users whose offline time has expired.
   - **OFFLINE Events**: Remove the user from `online_users` and add their reactivation time to the heap.
   - **MESSAGE Events**: Increment the mention counts based on the `mentions_string`.
     - `ALL`: Increment all users' counts.
     - `HERE`: Increment only online users' counts.
     - `id<number>`: Increment specific users' counts.

4. **Returning the Result**
   - The final `mentions` array contains the total mentions for each user.

---

# Code Complexity

1. **Time Complexity**:
   - Sorting events: `O(n log n)` where `n` is the number of events.
   - Processing events: Each event is processed once. Heap operations are `O(log u)` where `u` is the number of users.
   - Total: `O(n log n + n log u)`.

2. **Space Complexity**:
   - `online_users`: `O(u)` where `u` is the number of users.
   - `offline_users`: `O(u)`.
   - Total: `O(u)`.

---

# Final Python Code

```python
import heapq

def countMentionsPerUser(numberOfUsers, events):
    # Step 1: Sort events by timestamp and prioritize OFFLINE over MESSAGE
    events.sort(key=lambda x: (int(x[1]), x[0] == "MESSAGE"))

    # Step 2: Initialize data structures
    mentions = [0] * numberOfUsers
    online_users = set(range(numberOfUsers))  # All users initially online
    offline_users = []  # Min-heap to track (timestamp_when_online, user_id)

    # Step 3: Process events
    for event in events:
        event_type, timestamp, data = event
        timestamp = int(timestamp)

        # Reactivate users whose offline time has expired
        while offline_users and offline_users[0][0] <= timestamp:
            _, user_id = heapq.heappop(offline_users)
            online_users.add(user_id)

        # Handle events
        if event_type == "OFFLINE":
            user_id = int(data)
            online_users.remove(user_id)
            heapq.heappush(offline_users, (timestamp + 60, user_id))

        elif event_type == "MESSAGE":
            if data == "ALL":
                for user_id in range(numberOfUsers):
                    mentions[user_id] += 1
            elif data == "HERE":
                for user_id in online_users:
                    mentions[user_id] += 1
            else:
                for token in data.split():
                    if token.startswith("id"):
                        user_id = int(token[2:])
                        mentions[user_id] += 1

    return mentions
```

---

# Example Test Cases

### Example 1
**Input**:
```python
numberOfUsers = 2
events = [
    ["MESSAGE", "10", "id1 id0"],
    ["OFFLINE", "11", "0"],
    ["MESSAGE", "71", "HERE"]
]
```
**Output**:
```python
[2, 2]
```
**Explanation**:
1. At timestamp 10, both users are mentioned.
2. At timestamp 11, `id0` goes offline and returns at timestamp 71.
3. At timestamp 71, both users are online, so they are mentioned.

### Example 2
**Input**:
```python
numberOfUsers = 2
events = [
    ["MESSAGE", "10", "id1 id0"],
    ["OFFLINE", "11", "0"],
    ["MESSAGE", "12", "ALL"]
]
```
**Output**:
```python
[2, 2]
```
**Explanation**:
1. At timestamp 10, both users are mentioned.
2. At timestamp 12, `ALL` mentions all users, including `id0` who is offline.

---

This solution efficiently handles event processing and outputs the correct mentions for each user.


