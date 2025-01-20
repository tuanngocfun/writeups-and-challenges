# Palindrome Linked List

## Problem Statement
Given the head of a singly linked list, return `true` if the list is a palindrome or `false` otherwise.

### Example 1:
```
Input: head = [1,2,2,1]
Output: true
```

### Example 2:
```
Input: head = [1,2]
Output: false
```

### Constraints:
1. The number of nodes in the list is in the range [1, 10^5].
2. 0 <= Node.val <= 9

### Follow-Up:
Can you solve it in \(O(n)\) time and \(O(1)\) space?

---

## Approach
### Steps to Solve:
1. **Find the Middle of the Linked List:**
   Use the slow and fast pointer technique to identify the middle of the list.
2. **Reverse the Second Half:**
   Reverse the portion of the list starting from the middle to the end.
3. **Compare the Two Halves:**
   Compare the values of the first half and the reversed second half node by node.
4. **Return the Result:**
   If all values match, the list is a palindrome; otherwise, it is not.

---

## Pseudocode
```
function isPalindrome(head):
    if head is null or head.next is null:
        return true

    // Step 1: Find the middle of the list
    slow, fast = head, head
    while fast is not null and fast.next is not null:
        slow = slow.next
        fast = fast.next.next

    // Step 2: Reverse the second half of the list
    prev = null
    while slow is not null:
        temp = slow.next
        slow.next = prev
        prev = slow
        slow = temp

    // Step 3: Compare the two halves
    left, right = head, prev
    while right is not null:
        if left.val != right.val:
            return false
        left = left.next
        right = right.next

    return true
```

---

## Explanation of Each Part

### Code Implementation
- python code
```python
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        # Step 1: Find the middle of the linked list
        # 1, 2, 3, 2, 1
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        # Step 2: Reverse the second half of the linked list
        # slow = 3
        prev = None # init prev = None, iter 1: 3 -> None, iter 2: 2 -> 3 -> None
        while slow: # init slow = 3, iter 1: slow = 2. iter 2: slow = 1, last iter: slow = None
            temp = slow.next #init temp = 2, iter 1 temp = 1, iter 2 temp = None
            slow.next = prev
            prev = slow
            slow = temp
        #last iter: prev = 1 -> 2 -> 3 -> None
        
        # Step 3: Compare the first and second halves
        left, right = head, prev
        while right:  # Only need to check the second half
            if left.val != right.val:
                return False
            left = left.next
            right = right.next
        
        return True
```

-go code
```go
// Definition for singly-linked list.
type ListNode struct {
    Val  int
    Next *ListNode
}

func isPalindrome(head *ListNode) bool {
    if head == nil || head.Next == nil {
        return true
    }

    // Step 1: Find the middle of the list
    slow, fast := head, head
    for fast != nil && fast.Next != nil {
        slow = slow.Next // Slow pointer moves one step
        fast = fast.Next.Next // Fast pointer moves two steps
    }

    // Step 2: Reverse the second half of the list
    var prev *ListNode // Initialize prev to nil
    for slow != nil {
        temp := slow.Next // Store the next node
        slow.Next = prev  // Reverse the link
        prev = slow       // Move prev forward
        slow = temp       // Move slow forward
    }

    // Step 3: Compare the first half and the reversed second half
    left, right := head, prev
    for right != nil { // Iterate through the reversed half
        if left.Val != right.Val { // Compare values
            return false
        }
        left = left.Next // Move left pointer forward
        right = right.Next // Move right pointer forward
    }

    return true
}
```

### Step-by-Step Explanation
#### Step 1: Find the Middle of the Linked List
- The `slow` pointer moves one step at a time.
- The `fast` pointer moves two steps at a time.
- When the `fast` pointer reaches the end, the `slow` pointer is at the middle of the list.

#### Step 2: Reverse the Second Half
- Reverse the nodes from the middle to the end of the list using a loop.
- Keep track of the previous node to reverse the pointers.

#### Step 3: Compare the Two Halves
- Use two pointers, `left` (for the first half) and `right` (for the reversed second half).
- Compare the values of the nodes. If they all match, the list is a palindrome.

#### Step 4: Return the Result
- If all nodes match, return `true`; otherwise, return `false`.

---

## Code Complexity

### Time Complexity
- **Finding the Middle:** \(O(n/2) = O(n)\)
- **Reversing the Second Half:** \(O(n/2) = O(n)\)
- **Comparing the Two Halves:** \(O(n/2) = O(n)\)
- **Total:** \(O(n)\)

### Space Complexity
- \(O(1)\): No extra space is used, only pointers are updated.

---

## Test Cases

### Example Tests
```go
func Test_isPalindrome(t *testing.T) {
    type args struct {
        head []int
    }
    tests := []struct {
        name string
        args args
        want bool
    }{
        {
            name: "Case 1: [1,2,2,1] => true",
            args: args{
                head: []int{1, 2, 2, 1},
            },
            want: true,
        },
        {
            name: "Case 2: [1,2] => false",
            args: args{
                head: []int{1, 2},
            },
            want: false,
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            head := buildLinkedList(tt.args.head)
            got := isPalindrome(head)
            if got != tt.want {
                t.Errorf("isPalindrome(%v) = %v, want %v", tt.args.head, got, tt.want)
            }
        })
    }
}
```

---

## Benchmark
```go
func Benchmark_isPalindrome(b *testing.B) {
    largeInput := make([]int, 0, 1_0000)
    for i := 1; i <= 5000; i++ {
        largeInput = append(largeInput, i)
    }
    for i := 5000; i >= 1; i-- {
        largeInput = append(largeInput, i)
    }

    for i := 0; i < b.N; i++ {
        head := buildLinkedList(largeInput)
        _ = isPalindrome(head)
    }
}
```

