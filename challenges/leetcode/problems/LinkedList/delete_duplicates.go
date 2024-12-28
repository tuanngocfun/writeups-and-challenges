package linkedlist

/**
 * 1. Create a dummy node pointing to the head of the list.
 * 2. Initialize two pointers: 
 *      - `prev` starts at the dummy node.
 *      - `head` is used to traverse the list.
 * Key Idea
 * 3. Traverse the list using the `head` pointer:
 *      - If `head` and `head.next` have the same value:
 *          - Move `head` forward while the value remains the same.
 *          - Update `prev.next` to skip all duplicate nodes by pointing to `head.next`.
 *      - If no duplicate is found:
 *          - Move `prev` forward to the current node.
 * 4. Move `head` forward at every step.
 * 5. Return dummy.next as the new head of the modified list.
 */
func deleteDuplicates(head *ListNode) *ListNode {
    dummy := &ListNode{Next: head}
    prev := dummy

    for head != nil {
        if head.Next != nil && head.Val == head.Next.Val {
            for head.Next != nil && head.Val == head.Next.Val {
                head = head.Next
            }
            prev.Next = head.Next
        } else {
            prev = prev.Next
        }
        head = head.Next
    }
    return dummy.Next
}
