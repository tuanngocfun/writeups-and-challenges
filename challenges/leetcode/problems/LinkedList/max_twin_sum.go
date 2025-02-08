package linkedlist

/**
 * Steps:
 * 1. Use the fast and slow pointer technique to find the middle of the list.
 * 2. Reverse the second half of the linked list.
 * 3. Traverse both halves simultaneously to calculate the maximum twin sum.
 * 4. Return the highest sum found.
 */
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

