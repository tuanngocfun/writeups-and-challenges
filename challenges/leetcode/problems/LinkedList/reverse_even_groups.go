package linkedlist

func reverseEvenLengthGroups(head *ListNode) *ListNode {
    if head == nil {
        return nil
    }

    dummy := &ListNode{Next: head}
    prev := dummy
    groupSize := 1

    for prev.Next != nil {
        groupStart := prev.Next
        curr := groupStart
        count := 0

        // Traverse the current group to determine its size.
        for curr != nil && count < groupSize {
            curr = curr.Next
            count++
        }

        // If the group size is even, reverse the group.
        if count%2 == 0 {
            prev.Next = reverseGroup(groupStart, count)
            groupStart.Next = curr // Connect the reversed group to the next part of the list.
            prev = groupStart      // Move prev to the tail of the reversed group.
        } else {
            // Move prev to the tail of the current group.
            for i := 0; i < count; i++ {
                prev = prev.Next
            }
        }

        groupSize++ // Increment group size for the next group.
    }

    return dummy.Next
}

// reverseGroup reverses the first 'k' nodes of the linked list starting from 'head'.
func reverseGroup(head *ListNode, k int) *ListNode {
    var prev *ListNode
    curr := head

    for k > 0 && curr != nil {
        nextNode := curr.Next
        curr.Next = prev
        prev = curr
        curr = nextNode
        k--
    }

    return prev
}

