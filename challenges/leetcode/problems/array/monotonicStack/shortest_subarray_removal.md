# Problem Statement

**1574. Shortest Subarray to be Removed to Make Array Sorted**

Given an integer array `arr`, remove a subarray (can be empty) from `arr` such that the remaining elements in `arr` are non-decreasing.

Return the length of the shortest subarray to remove.

A subarray is a contiguous subsequence of the array.

---

### Example 1:

**Input:**
```
arr = [1, 2, 3, 10, 4, 2, 3, 5]
```
**Output:**
```
3
```
**Explanation:**
The shortest subarray to remove is `[10, 4, 2]` of length 3. The remaining elements `[1, 2, 3, 3, 5]` are sorted. Another valid solution is `[3, 10, 4]`.

### Example 2:

**Input:**
```
arr = [5, 4, 3, 2, 1]
```
**Output:**
```
4
```
**Explanation:**
Since the array is strictly decreasing, we can only keep one element. The shortest subarray to remove has length 4.

### Example 3:

**Input:**
```
arr = [1, 2, 3]
```
**Output:**
```
0
```
**Explanation:**
The array is already sorted.

---

## Constraints:
- `1 <= arr.length <= 10^5`
- `0 <= arr[i] <= 10^9`

---

## Pseudocode

1. **Initialize variables:**
   - Find the longest non-decreasing prefix (`left`).
   - Find the longest non-decreasing suffix (`right`).
   - Compute the initial minimum subarray length to remove by keeping either the prefix or suffix.

2. **Two-pointer merging:**
   - Use two pointers (`i` for prefix and `j` for suffix).
   - Check if elements from the prefix can merge with the suffix.
   - Adjust the pointers and update the minimum subarray length to remove.

3. **Return the result.**

---

### Pseudocode Implementation:

```plaintext
function findLengthOfShortestSubarray(arr):
    n = length of arr

    # Step 1: Find the longest non-decreasing prefix
    left = 0
    while left + 1 < n and arr[left] <= arr[left + 1]:
        left += 1

    # If the entire array is already sorted
    if left == n - 1:
        return 0

    # Step 2: Find the longest non-decreasing suffix
    right = n - 1
    while right > 0 and arr[right - 1] <= arr[right]:
        right -= 1

    # Step 3: Initialize minimum removal
    min_remove = min(n - left - 1, right)

    # Step 4: Merge prefix and suffix using two pointers
    i = 0
    while i <= left and right < n:
        if arr[i] <= arr[right]:
            min_remove = min(min_remove, right - i - 1)
            i += 1
        else:
            right += 1

    return min_remove
```

---

## Instructions for Implementation

1. **Step 1:** Identify the longest non-decreasing prefix.
   - Traverse the array from the start and stop at the first decrease.

2. **Step 2:** Identify the longest non-decreasing suffix.
   - Traverse the array from the end and stop at the first decrease.

3. **Step 3:** Compute the minimum removals initially based on keeping only the prefix or suffix.

4. **Step 4:** Use two pointers to merge the prefix and suffix.
   - Increment the pointer for the prefix if it can merge with the suffix.
   - Adjust the suffix pointer otherwise.
   - Update the result for minimum removals dynamically.

5. **Step 5:** Return the result as the minimum removals required to sort the array.

---

## Code Implementation

```python
class Solution:
    def findLengthOfShortestSubarray(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        n = len(arr)

        # Find the longest non-decreasing subarray from the start
        left = 0
        while left + 1 < n and arr[left] <= arr[left + 1]:
            left += 1

        # If the entire array is already sorted
        if left == n - 1:
            return 0

        # Find the longest non-decreasing subarray from the end
        right = n - 1
        while right > 0 and arr[right - 1] <= arr[right]:
            right -= 1

        # Current minimum removal is to keep left or right
        min_remove = min(n - left - 1, right)

        # Try to merge the two portions using two pointers
        i = 0
        while i <= left and right < n:
            if arr[i] <= arr[right]:
                min_remove = min(min_remove, right - i - 1)
                i += 1
            else:
                right += 1

        return min_remove
```

---

## Detailed Explanation of Code

1. **Find the Longest Prefix:**
   ```python
   left = 0
   while left + 1 < n and arr[left] <= arr[left + 1]:
       left += 1
   ```
   - Traverse the array to find the longest non-decreasing prefix.
   - Stop when the sequence starts decreasing.

2. **Check if Already Sorted:**
   ```python
   if left == n - 1:
       return 0
   ```
   - If the entire array is sorted, return `0` as no elements need to be removed.

3. **Find the Longest Suffix:**
   ```python
   right = n - 1
   while right > 0 and arr[right - 1] <= arr[right]:
       right -= 1
   ```
   - Traverse the array from the end to find the longest non-decreasing suffix.
   - Stop when the sequence starts decreasing.

4. **Initialize Minimum Removals:**
   ```python
   min_remove = min(n - left - 1, right)
   ```
   - Consider removing everything except the prefix or suffix initially.

5. **Merge Prefix and Suffix:**
   ```python
   i = 0
   while i <= left and right < n:
       if arr[i] <= arr[right]:
           min_remove = min(min_remove, right - i - 1)
           i += 1
       else:
           right += 1
   ```
   - Use two pointers to dynamically merge the prefix and suffix.
   - Update `min_remove` as smaller subarrays are identified.

6. **Return the Result:**
   ```python
   return min_remove
   ```

---

## Time and Space Complexity

1. **Time Complexity:**
   - Finding the prefix and suffix: **O(n)**.
   - Two-pointer merging: **O(n)**.
   - **Total:** **O(n)**.

2. **Space Complexity:**
   - No additional space used apart from variables.
   - **Total:** **O(1)**.

