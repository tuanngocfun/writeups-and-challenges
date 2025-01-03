package linkedlist

/**
 * Swaps the kth node from the beginning and the kth node from the end in a linked list.
 *
 * Steps:
 * 1. Find the kth node from the beginning using a single traversal.
 * 2. Use two pointers to find the kth node from the end.
 * 3. Swap their values (no need to swap the nodes themselves).
 */
// 2 pointers approach
func swapNodes(head *ListNode, k int) *ListNode {
    // find kth node
    first := head
    for i := 1; i < k; i++ {
        first = first.Next
    }

    // 2 pointers
    fast := first
    slow := head
    for fast.Next != nil {
        slow = slow.Next
        fast = fast.Next
    }

    // swap
    first.Val, slow.Val = slow.Val, first.Val

    return head
}
