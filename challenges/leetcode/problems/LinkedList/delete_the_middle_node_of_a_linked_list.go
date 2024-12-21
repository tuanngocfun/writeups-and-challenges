package linkedlist

type ListNode struct {
    Val  int
    Next *ListNode
}
/**
 * 1. count number node n in linked list
 * 2. middleIndex = floor(n/2)
 * 3. if middleIndex == 0 return head.next // remove head
 * 4. init temp pointer p = head
 * 5. iter i from 0 to middleIndex - 1: p = p.next // p in front of middle node
 * 6. p.next = p.next.next
 * 7. return head*/
func deleteMiddle(head *ListNode) *ListNode {
    if head == nil || head.Next == nil {
        return nil
    }

    length := 0
    temp := head
    for temp != nil {
        length++
        temp = temp.Next
    }

    mid := length / 2
    if mid == 0 {
        return head.Next
    }

    curr := head
    for i := 0; i < mid-1; i++ {
        curr = curr.Next
    }

    curr.Next = curr.Next.Next
    return head
}
