// Definition for singly-linked list.
// #[derive(PartialEq, Eq, Clone, Debug)]
// pub struct ListNode {
//     pub val: i32,
//     pub next: Option<Box<ListNode>>,
// }
//
// impl ListNode {
//     #[inline]
//     pub fn new(val: i32) -> Self {
//         ListNode { next: None, val }
//     }
// }

impl Solution {
    pub fn reverse_list(
        head: Option<Box<ListNode>>,
    ) -> Option<Box<ListNode>> {
        let mut previous = None;
        let mut current = head;

        while let Some(mut node) = current {
            let next = node.next.take();
            node.next = previous;
            previous = Some(node);
            current = next;
        }

        previous
    }
}