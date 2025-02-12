package linkedlist

// removeElements removes all nodes with the given value from the linked list.
func removeElements(head *ListNode, val int) *ListNode {
    dummy := &ListNode{Next: head} // Dummy node to handle edge cases
    prev, curr := dummy, head

    for curr != nil {
        if curr.Val == val {
            prev.Next = curr.Next // Skip the current node
        } else {
            prev = curr // Move prev forward
        }
        curr = curr.Next // Move current forward
    }
    return dummy.Next
}

