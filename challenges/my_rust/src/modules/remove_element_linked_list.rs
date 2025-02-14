use std::option::Option::{self, Some, None};

// Definition for singly-linked list.
#[derive(PartialEq, Eq, Debug)]
pub struct ListNode {
    pub val: i32,
    pub next: Option<Box<ListNode>>,
}

impl ListNode {
    #[inline]
    pub fn new(val: i32) -> Self {
        ListNode { next: None, val }
    }
}

pub struct Solution;

impl Solution {
    pub fn remove_elements(head: Option<Box<ListNode>>, val: i32) -> Option<Box<ListNode>> {
        let mut dummy = Box::new(ListNode { val: 0, next: head });
        let mut prev = &mut dummy;
        
        while let Some(mut node) = prev.next.take() {
            if node.val == val {
                prev.next = node.next.take();
            } else {
                prev.next = Some(node);
                prev = prev.next.as_mut().unwrap();
            }
        }
        
        dummy.next
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn list_from_vec(values: Vec<i32>) -> Option<Box<ListNode>> {
        let mut head = None;
        let mut tail = &mut head;
        
        for &val in values.iter() {
            let new_node = Box::new(ListNode::new(val));
            *tail = Some(new_node);
            tail = &mut tail.as_mut().unwrap().next;
        }
        
        head
    }

    fn vec_from_list(mut head: Option<Box<ListNode>>) -> Vec<i32> {
        let mut values = Vec::new();
        while let Some(node) = head {
            values.push(node.val);
            head = node.next;
        }
        values
    }

    #[test]
    fn test_remove_elements() {
        let head = list_from_vec(vec![1, 2, 6, 3, 4, 5, 6]);
        let result = Solution::remove_elements(head, 6);
        assert_eq!(vec_from_list(result), vec![1, 2, 3, 4, 5]);

        let head = list_from_vec(vec![7, 7, 7, 7]);
        let result = Solution::remove_elements(head, 7);
        assert_eq!(vec_from_list(result), vec![]);
        
        let head = list_from_vec(vec![1, 2, 3, 4, 5]);
        let result = Solution::remove_elements(head, 6);
        assert_eq!(vec_from_list(result), vec![1, 2, 3, 4, 5]);
    }
}

