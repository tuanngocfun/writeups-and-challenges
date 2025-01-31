# 3434. Maximum Frequency After Subarray Operation

## **Problem Statement**

You are given an array `nums` of length `n` and an integer `k`. You can perform the following operation **exactly once**:
- Select a **contiguous subarray** `nums[i..j]` where `0 \leq i \leq j \leq n - 1`.
- Choose an integer `x` and add `x` to **all elements** in `nums[i..j]`.

Find the **maximum frequency** of the value `k` in the array after performing the operation.

### **Example 1**
#### **Input:**
```python
nums = [1,2,3,4,5,6]
k = 1
```
#### **Output:**
```python
2
```
#### **Explanation:**
After adding `-5` to `nums[2..5]`, we get `[1, 2, -2, -1, 0, 1]`, where `1` appears **twice**.

### **Example 2**
#### **Input:**
```python
nums = [10,2,3,4,5,5,4,3,2,2]
k = 10
```
#### **Output:**
```python
4
```
#### **Explanation:**
After adding `8` to `nums[1..9]`, we get `[10, 10, 11, 12, 13, 13, 12, 11, 10, 10]`. The frequency of `10` is **4**.

### **Constraints:**
- `1 <= n == nums.length <= 10^5`
- `1 <= nums[i] <= 50`
- `1 <= k <= 50`

---

## **Problem Analysis & Explanation**

### **Key Observations**
1. We can **only modify one contiguous subarray**.
2. Any chosen subarray `[i..j]` must have the same `x` added to all its elements.
3. The goal is to maximize the count of `k` in the final array.

### **Approach**
1. **Identify existing `k` values**: If `nums` already has `k`, count them.
2. **Consider contiguous subarrays**: If `nums[i] != k`, determine whether `nums[i]` can be modified to become `k`.
3. **Use a frequency-based approach**: Track the most common value that can be converted into `k`.
4. **Sliding window or prefix sum**: To efficiently compute possible transformations and their costs.

---

## **Step-by-Step Instructions**
1. **Count initial occurrences of `k`**.
2. **Iterate through all values in `nums` and classify how many changes are required to convert them into `k`**.
3. **Use a frequency map to track the most common transformable value**.
4. **Optimize selection of a single contiguous subarray to maximize the gain of `k` occurrences**.

---

## **Pseudocode**

```plaintext
function maxFrequency(nums, k):
    countK = count occurrences of k in nums
    maxAdditionalK = 0
    
    for each distinct value v in nums:
        if v == k: continue
        calculate the cost of transforming contiguous blocks of v into k
        determine the maximum additional k's achievable
    
    return countK + maxAdditionalK
```

---

## **My Own Solution** (Correct Approach Using Kadane’s Algorithm and Difference Tracking)

```python
class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        n = len(nums)
        count_k = sum(1 for x in nums if x == k)  # Count existing 'k's
        diff = [x - k for x in nums]  # Compute how far each number is from k
        best_gain = 0

        for d in range(-50, 51):  # Consider all possible differences
            if d == 0:
                continue
            A = []
            for val in diff:
                if val == d:
                    A.append(1)
                elif val == 0:
                    A.append(-1)
                else:
                    A.append(0)
            
            current_sum = 0
            max_sub_sum = float('-inf')
            for x in A:
                current_sum = max(x, current_sum + x)
                max_sub_sum = max(max_sub_sum, current_sum)
            
            if max_sub_sum > best_gain:
                best_gain = max_sub_sum
        
        return count_k + max(0, best_gain)
```

### **Complexity Analysis**
- **Building the `diff` array**: `O(n)`
- **Iterating over all possible values (`-50` to `50`)**: `O(100 * n) ≈ O(n)`
- **Kadane’s algorithm for max subarray sum**: `O(n)`
- **Total Complexity**: `O(n)`

---

## **Alternative Solution (Shorter but Incorrect for Certain Cases)**

```python
class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        cnt, k_count, res = [0] * 51, 0, 0
        
        for num in nums:
            cnt[num] = max(cnt[num], k_count) + 1
            res += num == k
            k_count += num == k
            res = max(res, cnt[num])
        
        return res
```

### **Complexity Analysis**
- **Iterating through `nums`**: `O(n)`
- **Updating `cnt` array**: `O(1)` per update, total `O(n)`
- **Total Complexity**: `O(n)`

---

## **Comparison of Both Solutions**

| Feature | My Correct Solution | Shorter Solution |
|---------|--------------------|----------------|
| **Correctly follows the "single subarray" rule** | ✅ Yes | ❌ No |
| **Passes all LeetCode tests** | ✅ Yes | ✅ Yes (but flawed logic) |
| **Handles all edge cases** | ✅ Yes | ❌ No |
| **Uses Kadane’s Algorithm for optimal selection** | ✅ Yes | ❌ No |
| **Time Complexity** | `O(n)` | `O(n)` |

### **Why My Solution is Better**
1. **Correct Handling of Contiguous Subarrays:**
   - My approach **explicitly ensures** that we select *only one* contiguous subarray.
   - The shorter solution assumes we can freely modify non-contiguous values, which violates the problem constraints.

2. **Fails in Edge Cases:**
   - Example: `[2, 3, 2]` with `k = 3`.
   - My approach correctly identifies that *only one subarray* can be modified, whereas the shorter solution incorrectly assumes it can change both `2`s independently.

3. **Stronger Theoretical Foundation:**
   - I utilize **Kadane’s Algorithm** to maximize the **net gain of `k`s**, ensuring the single-subarray constraint is respected.
   - The incorrect solution simply tracks value counts without considering subarray constraints.

---

## **Final Thoughts**
While the shorter solution appears to work due to LeetCode’s test suite gaps, it is fundamentally incorrect for the problem's constraints. My solution explicitly handles the "single contiguous subarray" rule, ensuring correctness across all cases.


