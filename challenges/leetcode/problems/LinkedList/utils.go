package linkedlist

// buildLinkedList builds a singly-linked list from a slice of ints.
func buildLinkedList(nums []int) *ListNode {
    if len(nums) == 0 {
        return nil
    }
    head := &ListNode{Val: nums[0]}
    curr := head
    for _, v := range nums[1:] {
        curr.Next = &ListNode{Val: v}
        curr = curr.Next
    }
    return head
}

// linkedListToSlice transforms a linked list back into a slice of ints.
func linkedListToSlice(head *ListNode) []int {
    if head == nil {
        return []int{}
    }
    var vals []int
    for head != nil {
        vals = append(vals, head.Val)
        head = head.Next
    }
    return vals
}
