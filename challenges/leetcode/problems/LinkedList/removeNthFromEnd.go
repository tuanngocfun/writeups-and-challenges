package linkedlist

// ListNode definition for singly-linked list.
type ListNode struct {
    Val  int
    Next *ListNode
}

/**
 * 1. Create a dummy node pointing to the head of the list.
 * 2. Initialize two pointers, fast and slow, both starting at the dummy node.
 * Key Idea
 * 3. Move the fast pointer n + 1 steps ahead to create a gap of n nodes between fast and slow.
 * 4. Iterate while fast is not null:
 *      - Move both fast and slow pointers one step forward.
 * 5. At this point, slow is just before the node to be removed.
 * 6. Adjust slow.next to skip the target node: slow.next = slow.next.next.
 * 7. Return dummy.next as the new head of the modified list.
 */
func removeNthFromEnd(head *ListNode, n int) *ListNode {
    dummyNode := &ListNode{Next: head}

    slow, fast := dummyNode, dummyNode

    for i := 0; i <= n; i++ {
        fast = fast.Next
    }

    for fast != nil {
        fast = fast.Next
        slow = slow.Next
    }

    slow.Next = slow.Next.Next

    return dummyNode.Next
}
