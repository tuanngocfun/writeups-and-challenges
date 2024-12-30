#[derive(PartialEq, Eq, Clone, Debug)]
pub struct ListNode {
    pub val: i32,
    pub next: Option<Box<ListNode>>,
}

impl ListNode {
    #[inline]
    fn new(val: i32) -> Self {
        ListNode { next: None, val }
    }
}

pub fn swap_nodes(head: Option<Box<ListNode>>, k: i32) -> Option<Box<ListNode>> {
    // Node extraction
    let mut nodes = vec![];
    let mut current = &head;
    while let Some(node) = current {
        nodes.push(node.val);
        current = &node.next;
    }

    let len = nodes.len();
    let k = k as usize - 1;

    // Swap values
    nodes.swap(k, len - k - 1);

    // Reconstruct the linked list
    let mut dummy = Some(Box::new(ListNode::new(0)));
    let mut tail = &mut dummy;
    for val in nodes {
        tail.as_mut().unwrap().next = Some(Box::new(ListNode::new(val)));
        tail = &mut tail.as_mut().unwrap().next;
    }

    dummy.unwrap().next
}

fn main() {
    // Create linked list [1, 2, 3, 4, 5]
    let mut head = Some(Box::new(ListNode::new(1)));
    head.as_mut().unwrap().next = Some(Box::new(ListNode::new(2)));
    head.as_mut().unwrap().next.as_mut().unwrap().next = Some(Box::new(ListNode::new(3)));
    head.as_mut().unwrap().next.as_mut().unwrap().next.as_mut().unwrap().next = Some(Box::new(ListNode::new(4)));
    head.as_mut().unwrap().next.as_mut().unwrap().next.as_mut().unwrap().next.as_mut().unwrap().next = Some(Box::new(ListNode::new(5)));

    let k = 2;
    let result = swap_nodes(head, k);

    // Print the swapped linked list
    let mut current = &result;
    while let Some(node) = current {
        print!("{} ", node.val);
        current = &node.next;
    }
    // Output: 1 4 3 2 5
}
