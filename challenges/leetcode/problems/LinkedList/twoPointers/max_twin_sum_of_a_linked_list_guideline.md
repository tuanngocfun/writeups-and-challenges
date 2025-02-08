# Maximum Twin Sum of a Linked List (LeetCode 2130)

## **Problem Statement**
In a linked list of size `n` (where `n` is even), the `ith` node (0-indexed) is known as the **twin** of the `(n-1-i)th` node, if `0 <= i <= (n / 2) - 1`.

- The **twin sum** is defined as the sum of a node and its twin.
- Given the head of a linked list with an **even length**, return the **maximum twin sum** of the linked list.

### **Example 1**
#### **Input**
```
head = [5,4,2,1]
```
#### **Output**
```
6
```
#### **Explanation**
- Nodes **0 and 3** have twin sum `5 + 1 = 6`
- Nodes **1 and 2** have twin sum `4 + 2 = 6`
- Maximum twin sum = `max(6,6) = 6`

---
### **Example 2**
#### **Input**
```
head = [4,2,2,3]
```
#### **Output**
```
7
```
#### **Explanation**
- Twin sum calculations:
  - `4 + 3 = 7`
  - `2 + 2 = 4`
- Maximum twin sum = `max(7, 4) = 7`

---
### **Example 3**
#### **Input**
```
head = [1,100000]
```
#### **Output**
```
100001
```
#### **Explanation**
- Only one twin sum possible: `1 + 100000 = 100001`

---
## **Constraints**
- `2 <= n <= 10^5` (Even number of nodes)
- `1 <= Node.val <= 10^5`

## **Solution Approach**
### **Key Observations**
1. The **first half of the list** corresponds to the **second half in reverse order**.
2. Instead of using extra space, **reverse the second half in place**.
3. Use **two pointers** to traverse both halves and compute the **maximum twin sum** efficiently.

---
## **Algorithm Steps**
1. **Find the middle of the linked list** using the **fast and slow pointer technique**.
2. **Reverse the second half** of the list.
3. **Traverse both halves simultaneously**, computing twin sums and keeping track of the maximum sum.
4. **Return the maximum twin sum** found.

---
## **Pseudocode**
```plaintext
function pairSum(head):
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    prev, curr = None, slow
    while curr:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next

    first, second = head, prev
    maxSum = 0
    while second:
        maxSum = max(maxSum, first.val + second.val)
        first = first.next
        second = second.next

    return maxSum
```

---
## **Go Implementation**
### **File: `max_twin_sum.go`**
```go
package linkedlist

// pairSum finds the maximum twin sum in a linked list.
func pairSum(head *ListNode) int {
    if head == nil {
        return 0
    }

    // Step 1: Find the middle using fast and slow pointers
    slow, fast := head, head
    for fast != nil && fast.Next != nil {
        slow = slow.Next
        fast = fast.Next.Next
    }

    // Step 2: Reverse the second half of the linked list
    var prev *ListNode
    curr := slow
    for curr != nil {
        next := curr.Next
        curr.Next = prev
        prev = curr
        curr = next
    }

    // Step 3: Compute max twin sum
    maxSum := 0
    first, second := head, prev
    for second != nil {
        sum := first.Val + second.Val
        if sum > maxSum {
            maxSum = sum
        }
        first = first.Next
        second = second.Next
    }

    return maxSum
}
```

---
## **Test Cases**
### **File: `max_twin_sum_test.go`**
```go
package linkedlist

import (
    "testing"
)

func Test_pairSum(t *testing.T) {
    type args struct {
        head []int
    }
    tests := []struct {
        name string
        args args
        want int
    }{
        {
            name: "Case 1: Even Length List",
            args: args{head: []int{1, 2, 3, 4, 5, 6}},
            want: 7,
        },
        {
            name: "Case 2: Another Even Length List",
            args: args{head: []int{4, 2, 2, 3}},
            want: 7,
        },
        {
            name: "Case 3: Simple Twin Pair",
            args: args{head: []int{1, 100}},
            want: 101,
        },
        {
            name: "Case 4: Identical Values",
            args: args{head: []int{5, 5, 5, 5}},
            want: 10,
        },
        {
            name: "Case 5: Large Numbers",
            args: args{head: []int{10, 20, 30, 40, 50, 60}},
            want: 70,
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            head := buildLinkedList(tt.args.head)
            got := pairSum(head)
            if got != tt.want {
                t.Errorf("pairSum(%v) = %v, want %v", tt.args.head, got, tt.want)
            }
        })
    }
}
```

---
## **Complexity Analysis**
| Step | Time Complexity | Space Complexity |
|------|---------------|----------------|
| Finding the middle | O(n) | O(1) |
| Reversing second half | O(n) | O(1) |
| Computing max twin sum | O(n) | O(1) |
| **Total Complexity** | **O(n)** | **O(1)** |

---
## **Conclusion**
- **Optimized for efficiency** using **O(n) time** and **O(1) space**.
- **Avoids extra space** by reversing the second half in place.
- **Works efficiently for large linked lists**.

This solution ensures an optimal approach to solving the **Maximum Twin Sum of a Linked List** problem. 🚀


