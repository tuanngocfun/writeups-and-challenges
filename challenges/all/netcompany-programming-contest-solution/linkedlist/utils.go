package linkedlist

// buildLinkedList builds a singly-linked list from a slice of ints.
func buildLinkedList(nums []int) *ListNode {
    if len(nums) == 0 {
        return nil
    }
    head := &ListNode{Val: nums[0]}
    current := head
    for _, val := range nums[1:] {
        current.Next = &ListNode{Val: val}
        current = current.Next
    }
    return head
}

// linkedListToSlice converts a linked list back into a slice of ints.
func linkedListToSlice(head *ListNode) []int {
    var result []int
    for head != nil {
        result = append(result, head.Val)
        head = head.Next
    }
    return result
}
