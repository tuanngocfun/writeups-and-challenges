package linkedlist

/**
 * Swaps the kth node from the beginning and the kth node from the end in a linked list.
 *
 * Steps:
 * 1. Calculate the length of the linked list.
 * 2. Identify the kth node from the beginning and the kth node from the end.
 * 3. Swap their values (no need to swap the nodes themselves).
 */
func SwapNodes(head *ListNode, k int) *ListNode {
    // Step 1: Calculate the length of the list
    length := 0
    current := head
    for current != nil {
        length++
        current = current.Next
    }

    // Step 2: Identify the kth node from the start and the kth node from the end
    firstK := head
    for i := 1; i < k; i++ {
        firstK = firstK.Next
    }

    secondK := head
    for i := 1; i <= length-k; i++ {
        secondK = secondK.Next
    }

    // Step 3: Swap the values of the two nodes
    firstK.Val, secondK.Val = secondK.Val, firstK.Val

    return head
}
