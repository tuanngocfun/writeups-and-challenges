# Convert Binary Number in a Linked List to Integer

## Problem Statement
Given `head`, which is a reference node to a **singly linked list**, where:
- Each node contains a single digit: `0` or `1`.
- The linked list represents a **binary number**, where the **most significant bit (MSB)** is at the head.
- Convert the binary number into its **decimal equivalent**.

### Example 1:
```plaintext
Input: head = [1,0,1]
Output: 5
Explanation: The linked list represents binary 101, which is 5 in decimal.
```

### Example 2:
```plaintext
Input: head = [0]
Output: 0
Explanation: The linked list represents binary 0, which is 0 in decimal.
```

---

## Approach 1: Bitwise Manipulation (Optimal Solution)
We can efficiently compute the decimal value using **bitwise operations**.

### Key Observations:
1. **Shifting Left (`<<`) Multiplies by 2:**  
   - A binary number can be converted to decimal by multiplying each bit by increasing powers of 2.
   - Instead of manually keeping track of powers, we use a **left shift (`<<`)** to simulate multiplication by 2.
  
2. **Bitwise OR (`|`) Appends a Bit:**  
   - The OR operation ensures the new bit is appended correctly.

### Algorithm:
1. **Initialize `result = 0`**.
2. **Traverse the linked list**:
   - Shift `result` left (`result << 1`) to make space for the new bit.
   - Use **bitwise OR (`|`)** to add the current bit (`head.val`).
   - Move to the next node.
3. **Return `result`**.

### Code Implementation:
```python
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def getDecimalValue(self, head: ListNode) -> int:
        result = 0
        while head:
            result = (result << 1) | head.val  # Shift left and add the new bit
            head = head.next
        return result
```

---

## Step-by-Step Execution
For `head = [1,0,1]`, binary `101`:

| Step | `result` (Decimal) | `result` (Binary) | `head.val` | Operation |
|------|--------------------|------------------|------------|------------|
| Start | 0 | `000` | - | - |
| 1st node (1) | `(0 << 1) | 1 = 1` | `001` | 1 | `result = (0 << 1) | 1` |
| 2nd node (0) | `(1 << 1) | 0 = 2` | `010` | 0 | `result = (1 << 1) | 0` |
| 3rd node (1) | `(2 << 1) | 1 = 5` | `101` | 1 | `result = (2 << 1) | 1` |

**Final Output:** `5`

---

## Why Bitwise Operations Work Efficiently
1. **Left Shift (`<< 1`)**
   - Moves all bits left by one position (multiplying by 2).
   - Prepares space for the next bit.

2. **Bitwise OR (`|`)**
   - Ensures the new bit (`head.val`) is appended at the correct position.

### Efficiency Comparison
| Approach | Time Complexity | Space Complexity | Notes |
|----------|----------------|------------------|-------|
| **Bitwise Manipulation** | **O(n)** | **O(1)** | Best for performance and memory efficiency. |
| **String Conversion** | **O(n)** | **O(n)** | Requires extra storage. |

---

## Alternative Approach: String Conversion
Another way to solve this is by storing binary digits in a string and converting using `int()`.

### Algorithm:
1. **Create a binary string** by concatenating node values.
2. **Convert to decimal** using `int(binary_str, 2)`.
3. **Return the result**.

### Implementation:
```python
def getDecimalValue(head: ListNode) -> int:
    binary_str = ""
    while head:
        binary_str += str(head.val)  # Build binary number as a string
        head = head.next
    return int(binary_str, 2)  # Convert binary to decimal
```

**Drawback:** Extra space is required for the string.

---

## Conclusion
- **Bitwise shifting (`<<`) is the optimal approach.**
- **String conversion (`int(binary, 2)`) is easier but less efficient.**
- **Runs in O(n) time and O(1) space, making it ideal for linked lists.**

This method is widely used in **bit manipulation problems** and **binary-to-decimal conversions**. 🚀

