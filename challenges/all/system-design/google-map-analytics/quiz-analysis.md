# Google Map Quiz: Complete Explanation and Analysis

## **Question 1: What is a problem with using quad trees to estimate time of arrival?**  
✅ **Correct Answer:**  
**"Quad trees do not store pathway information and hence are not suited for road networks."**  

### **Explanation from Image:**  
> **"All of the points are true. But only one highlights the problem with calculating ETA."**  

### **Analysis:**  
Quad trees are **spatial partitioning structures** that divide space into quadrants, making them efficient for spatial lookups and range queries. However, they lack direct **pathway information** like roads, making them **inefficient for travel time estimation**.  

- **Why not the other options?**  
  - *"They require many jumps to get from the root to the region in focus."* → True for tree structures, but does not directly impact ETA calculations.  
  - *"Some proximity information may be lost using quadtrees similar to the problems in GeoHash."* → Proximity loss is a known issue, but ETA estimation is more affected by missing pathway data.  
  - *"A quad-tree may need hundreds of pointers in each node pointing to the targets in that region."* → Large tree sizes impact efficiency but are not the main reason quad trees fail at ETA.  

### **Final Thought:**  
Quad trees **are not designed** for road networks because they do not store path connectivity, which is essential for estimating travel time.

---

## **Question 2: What is a benefit of using GeoHashes?**  
✅ **Correct Answer:**  
**"They are efficient to calculate for a given latitude and longitude."**  

### **Explanation from Image:**  
> **"GeoHashes are fixed-length binary strings. They provide approximate proximity filters through prefix matching. GeoHashes perform poorly near the poles since the concept of north or west makes little sense there. They are efficient to calculate."**  

### **Analysis:**  
GeoHashes **encode latitude and longitude** into a single string, allowing for **efficient spatial indexing** and approximate location searches.  

- **Why not the other options?**  
  - *"It provides a variable-length bit encoding for different locations."* → GeoHashes use **fixed-length** encoding, not variable-length.  
  - *"They accurately predict the proximity of a point to nearby points."* → GeoHashes allow prefix-based searches but do **not always** accurately predict proximity due to distortions at **borders**.  
  - *"GeoHashes are accurate region specifiers near the north and south poles."* → GeoHashes actually **perform poorly near the poles** due to longitude distortion.  

### **Final Thought:**  
GeoHashes are **fast and efficient** for **latitude/longitude calculations**, but they have **proximity issues near region boundaries and poles**.

---

## **Question 3: What would be a good heuristic for estimating time of arrival?**  
✅ **Correct Answer:**  
**"The Cartesian distance to destination divided by vehicle speed."**  

### **Explanation from Image:**  
> **"Cartesian distance is easy to calculate and a good approximation for most destinations."**  

### **Analysis:**  
The **Cartesian (Euclidean) distance** is the straight-line distance between two points and serves as a **simple heuristic** for ETA estimation.  

- **Why not the other options?**  
  - *"The distance between two points on a Hilbert curve divided by the speed of the vehicle."* → Hilbert curves are used for spatial locality, not ETA.  
  - *"The Manhattan distance to destination divided by vehicle speed."* → Useful for grid-like cities, but not universally applicable.  
  - *"The radial distance to destination considering the curvature of the earth divided by vehicle speed."* → Overcomplicates ETA, since Earth's curvature is negligible over short distances.  

### **Final Thought:**  
**Cartesian distance** is a **fast and reasonable approximation** for ETA when additional road constraints are **not available**.

---

## **Question 4: Which of the following is true for A-star search?**  
✅ **Correct Answer:**  
**"It chooses a good approximate route amongst many routes efficiently."**  

### **Explanation from Image:**  
> **"A-star search helps prioritize possibilities and compute routes efficiently."**  

### **Analysis:**  
A\* is a **pathfinding algorithm** that finds the shortest path using a combination of **cost function (g) and heuristic function (h)**.  

- **Why not the other options?**  
  - *"It scales well as more points are added to a map."* → **False**, A\* struggles with large maps due to high memory usage.  
  - *"It splits regions into hubs allowing efficient sub-region routing."* → **False**, hierarchical routing techniques (like contraction hierarchies) do this, not A\*.  
  - *"It splits the problem of routing into traffic-intensive and light routes."* → **False**, A\* does not inherently consider traffic, though it can be modified to do so.  

### **Final Thought:**  
A\* **efficiently finds the shortest path**, but **does not scale well** for very large maps and does **not inherently consider traffic**.

---

## **Question 5: Which of the following techniques help reduce the search space to find an optimal route?**  
✅ **Correct Answer (only accepted by the quiz):**  
**"Selecting region or hub centers for closely connected points."**  

### **Explanation from Image:**  
> **"Condensing all points in a hub into a single point helps reduce the search space. The other options of precomputing paths and using historical data are based on tradeoffs."**  

### **Analysis:**  
This question focuses on **reducing search space** rather than general optimizations.  

- **Why not the other options?**  
  - *"Using historical data to find optimal choices to reach a destination."* → Helps **improve routing**, but does not **reduce search space**.  
  - *"Precomputing optimal paths to commonly used spaces like stadiums and airports."* → Optimizes speed but **does not reduce overall search space**.  
  - *"Using heat maps to encourage or discourage path choice in routing algorithms."* → Influences routing but does not directly reduce search space.  

### **Final Thought:**  
The **best way to reduce search space** is **regionalization (hubs and clusters)**, which limits the number of possible paths the algorithm must explore.

---

## **Question 6: What network protocol would be suitable for broadcasting traffic updates to affected clients?**  
✅ **Correct Answer:**  
**"Server-Sent Events over HTTP long poll."**  

### **Explanation from Image:**  
> **"UDP updates do not require acknowledgments or buffering making it suitable for low-priority updates. Since the server sends data in the case of traffic updates we should use a suitable technology like server-sent events for these updates."**  

### **Final Thought:**  
SSE is **ideal for real-time traffic updates** because it allows the server to **push** updates as soon as they are available.

