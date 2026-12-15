use std::collections::HashSet;

#[derive(PartialEq, Eq, Clone, Debug)]
pub struct ListNode {
    pub val: i32,
    pub next: Option<Box<ListNode>>,
}

struct Solution{}

impl Solution{
    fn linkedListCycle(Self,head:Option<Box<ListNode>>)->bool{
        let mut seen : HashSet<ListNode> = HashSet::new();
        let mut tmp_node :Option<&Box<ListNode>> = head.as_ref();

        while let Some(node) = tmp_node{
            let address = &**node as *const ListNode;

            if seen.contains(address){
                return true;
            }
            seen.insert(address.as_ref());
            tmp_node = node.next.as_ref();
        }
        return false;
    }
}

