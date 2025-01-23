# Technical Interview: Understanding Git, Diff Algorithms, and System Design

This guide focuses on technical topics like how Git differentiates file changes, the underlying algorithms like Myers' Diff, and strategies for system design questions.

---

## **How Git Differentiates File Changes**

Git is a version control system that tracks changes in files over time. When you run `git commit`, Git creates a snapshot of the current state of your files. To determine the differences between two snapshots (commits), Git uses a diff algorithm.

### **Steps Git Uses to Detect Changes**
1. **File Content Storage:**
   - Git stores each file as a blob (binary large object).
   - Each blob is identified using a SHA-1 or SHA-256 hash.

2. **Compare Blobs:**
   - When you compare two commits, Git retrieves the blobs for each file from those commits.
   - If the blobs are identical, Git concludes there are no changes.

3. **Apply Diff Algorithm:**
   - If the blobs differ, Git uses the Myers' Diff Algorithm to find the minimal set of changes required to transform one file into the other.
   - Changes are categorized as:
     - **Added lines:** Marked with a `+`.
     - **Deleted lines:** Marked with a `-`.
     - **Unchanged lines:** Shown without modifications.

### **Git Diff Example**
#### Old File (commit A):
```
Hello World
This is a test
Goodbye
```

#### New File (commit B):
```
Hello World
This is an example
Goodbye
And one more line
```

#### Result of `git diff`:
```
 Hello World
-This is a test
+This is an example
 Goodbye
+And one more line
```

---

## **Myers' Diff Algorithm**
Git relies on the Myers' Diff Algorithm to efficiently compute differences between two versions of a file.

### **Key Concepts**
1. **Edit Graph:**
   - The algorithm represents the transformation of one sequence (file A) into another (file B) as a graph.
   - Each node `(i, j)` represents a position in file A and file B.
   - Edges correspond to operations:
     - **Delete:** Move down in the graph (remove a character from A).
     - **Insert:** Move right in the graph (add a character to B).
     - **Match:** Move diagonally if characters in A and B match.

2. **Shortest Path:**
   - The shortest path from the top-left corner `(0, 0)` to the bottom-right corner `(len(A), len(B))` represents the minimal edit sequence.

### **Pseudocode**
```python
def myers_diff(A, B):
    n, m = len(A), len(B)
    max_d = n + m
    V = {1: 0}  # Stores the farthest reach of each diagonal

    for d in range(max_d + 1):
        for k in range(-d, d + 1, 2):
            if k == -d or (k != d and V[k - 1] < V[k + 1]):
                x = V[k + 1]  # Insert operation
            else:
                x = V[k - 1] + 1  # Delete operation
            y = x - k

            # Diagonal move (match characters)
            while x < n and y < m and A[x] == B[y]:
                x += 1
                y += 1

            V[k] = x

            # Check if we reached the bottom-right corner
            if x >= n and y >= m:
                return reconstruct_path(V, A, B, d)

    return None

def reconstruct_path(V, A, B, d):
    # Optional: Logic to reconstruct the sequence of edits
    pass
```

### **Algorithm Complexity**
- **Time Complexity:** O(N * D), where D is the minimum number of edits.
- **Space Complexity:** O(D).

---

## **Practical Usage in Git**
1. **Highlighting Changes:**
   - `git diff` uses Myers' Diff to highlight added, removed, or modified lines.

2. **Merge Conflicts:**
   - During a merge, Git uses the same algorithm to identify and resolve overlapping changes.

3. **Blame View:**
   - The `git blame` command uses diff information to track which commit introduced a specific line of code.

---

## **Clarifying Questions for Diff Algorithms in Interviews**
When asked to explain or implement a diff algorithm, consider the following:

1. **Input/Output:**
   - "What type of input data should the algorithm handle? (e.g., strings, files)"
   - "Should the output include the full diff or just the edit distance?"

2. **Constraints:**
   - "Are there constraints on the input size?"
   - "Should the solution prioritize time or space efficiency?"

3. **Edge Cases:**
   - "What happens if the two inputs are identical?"
   - "How should the algorithm handle empty strings or large files?"

---

## **Structuring an Answer for Diff Algorithm Questions**

### 1. **Understand the Problem**
   - Summarize the task and confirm requirements.

### 2. **Plan the Solution**
   - Explain the choice of algorithm (e.g., Myers' Diff).
   - Discuss trade-offs (e.g., simplicity vs. performance).

### 3. **Implement the Solution**
   - Write clean and modular code with comments explaining each step.

### 4. **Test with Edge Cases**
   - Demonstrate correctness and efficiency with a variety of inputs.

---

By understanding how Git and diff algorithms work, you can effectively explain and implement solutions in technical interviews.

