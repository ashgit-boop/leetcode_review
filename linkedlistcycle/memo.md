# 141.Linked List Cycle (Python3, Rust)

## Step1 自力で頑張る(25分くらい)

- 問題の意味を理解するのに時間がかかったが、意外とやること単純
- 最初以下のコードでsubmitしたが通らず、困った。

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        tmp_node = head
        seen = []

        while tmp_node:
            seen.append(tmp_node.val) # ここが戦犯
            if tmp_node.next:
                if tmp_node.next.val in seen:
                    return True
                tmp_node = tmp_node.next
            else:
                return False
        return False  # head == Noneの時用


```

→ 見たことのあるnodeの「val」をseenという配列に追加していた。  
→ ループしているのかただ同じvalを持つnodeの再出現なのかの区別がつかなかった。  
→ こちらの解答Step1を一目見て何がダメかが一発で分かった : https://github.com/officermushroom-dotcom/leetcode_practice/pull/7/changes#diff-c6fcd3648a5df2b31b93a7e16936a3195925d46e0a8f9f92b853860145ee3bb5

→ seenに突っ込むべきなのはnodeそのもの。何をしている。

Step1で通ったコードは以下の通り :

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        tmp_node = head
        seen = []

        while tmp_node:
            seen.append(tmp_node)
            if tmp_node.next:
                if tmp_node.next in seen:
                    return True
                tmp_node = tmp_node.next
            else:
                return False
        return False  # head is Noneの時用

```

## Step2 整える、他の方のコードを見る

- leetcodeの（あてにならないかもしれない）runtimeの遅さを見て、絶対にほかに解法があると考える。が思いつかない。

- 以下を参考にして、seenを配列ではなくset()にするだけでだいぶ速くなった気がする。（メモリ使用量が増えたみたい？） : https://github.com/officermushroom-dotcom/leetcode_practice/pull/7/changes#diff-cd99e2f93073c4da86d24ba1497de2c8c22091d8349e204538f6bc681bbff0d6

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        tmp_node = head
        seen = set()

        while tmp_node:
            seen.add(tmp_node)
            if tmp_node.next:
                if tmp_node.next in seen:
                    return True
                tmp_node = tmp_node.next
            else:
                return False
        return False  # head == Noneの時用
```

- また同じ参考元から、seenを使わなくてもいけそうなことを知る。（ウサギと亀の解法？）
- こちらも参考にしました。  
  https://github.com/Tarec39/LeetCode_arai60/pull/2/changes
- 異なるスピードで2つのポインタを動かしていき、一致したらループが存在する。速いほうまたは速いほうの次の値がNoneであったらループはない。
- このようなやり方があるのかぐらいでよさそう。
- set()でやるやり方をちゃんと最初に書けて欲しかったなと反省。

```python
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False
```

- is と==の違い
  https://docs.google.com/document/d/11HV35ADPo9QxJOpJQ24FcZvtvioli770WWdZZDaLOfg/edit?tab=t.0#heading=h.45ot5ov2xt6j
  https://github.com/officermushroom-dotcom/leetcode_practice/pull/7/changes#r4356564294

  何となく自分の既知認識どおりだった。上記のコードのisを==でやってみたが出来はする。但しisのほうが速いことが多いみたい。

## Step3 ５分以内で書けるようにする

- しばらく時間を空けて久しぶりに書くとスルっと3分くらいで書けたが、前に書いたコードがなんだか複雑に見える。

```python
## 久しぶりに書いたコード

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        seen = set()
        tmp = head

        while tmp is not None:
            if tmp in seen:
                return True
            seen.add(tmp)
            tmp = tmp.next
        return False
```

- seen.add(tmp_node)をwhile文の一番最初にやっているため、.nextを見るような条件分岐がなされていた。Step3のコードのほうが直感的で見やすい。

- 以前少しleetcodeでRustのリスト実装を勉強したことがあったので、その時にAIにまとめてもらった資料を参考: https://gist.github.com/zhenzhen-boop/b9e3a1747867fcf956b4f6ab972c5ecc
- リストはRustでやるのはなかなか大変だぞ...って思ったけれどこの問題についてはleetcodeによってRustは準備されていなかった...
- なんとなくで書いてみたらAIにいろいろ直された...
  - node // &Box<ListNode>
  - \*node // Box<ListNode> の参照先へのアクセス
  - \*\*node // ListNode へのアクセス
  - &\*\*node // &ListNode
  - \*const ListNode // 不変な生ポインタ

```rust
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

```

## Step4 レビュー後

- 特に意識していたわけではないのだけれど、if文の条件がレビュー前のものと逆に書いている。

```python
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        node = head # 名前はtmp_nodeではなくnodeで行きましょう
        seen = set()

        while node is not None:
            if node not in seen:
                seen.add(node)
                node = node.next
                continue
            return True
        return False
```
