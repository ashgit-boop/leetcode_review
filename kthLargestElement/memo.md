# 703.Kth Largest Element In a Stream (Python3, Rust)

## Step1 自分で頑張る(20min.)

- 問題設定として、　　　　

```
0 <= nums.length <= 104
1 <= k <= nums.length + 1
```

なのでkが0なことはなさそうで、配列numsの長さは最初からk以上だということが保証されているから**init**での例外処理は特に思いつかない。

- 挿入関数を書こうと思ったがなぜかうまくいかず、とりあえず考えは合っていることを確かめるために、以下のコードを書いた。テストに無事通過。

```python
class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.nums = sorted(nums,reverse=True)

    def add(self, val: int) -> int:
        self.nums.append(val)
        self.nums = sorted(self.nums,reverse = True)
        return self.nums[self.k-1]

# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
```

- 挿入の関数は二分探索で探し挿入を実装しようと思っていた。（標準ライブラリにありそうだけど...）-> 発見したのでこちらを使おう。

```python
import bisect

class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.nums = sorted(nums)

    def add(self, val: int) -> int:
        bisect.insort(self.nums,val)
        return self.nums[-self.k]
```

- bisect.insort()は昇順専用らしいので最後の返す時のインデックスは-self.kにする。
- でもこれでも遅いかも...?
- よく調べたらbisect.insort()もO(N)だった(O(logN)とかだと勝手に思っていた)...諦めてほかの解法を調べてみる。
- でもbisectとinsort()は便利だから覚えておいて損はなさそう。

## Step2 他の方のコードを見る、整える

- 参考：
  - https://github.com/Tarec39/LeetCode_arai60/pull/5/changes
  - https://github.com/officermushroom-dotcom/leetcode_practice/pull/14/changes
  - https://github.com/tarinaihitori/leetcode/pull/8/changes
  - https://github.com/SanakoMeine/leetcode/pull/10
  - https://docs.google.com/document/d/11HV35ADPo9QxJOpJQ24FcZvtvioli770WWdZZDaLOfg/edit?tab=t.0#heading=h.27fbr1evpknb
  - https://docs.google.com/document/d/11HV35ADPo9QxJOpJQ24FcZvtvioli770WWdZZDaLOfg/edit?tab=t.0#heading=h.t2w1qof72ib2

- これらからヒープなるものを知る。聞いたことある。
- 使い方を読んだ。最小ヒープがpythonにあるのは知っていたが、今は最大ヒープもあるみたい。：
  https://docs.python.org/3/library/heapq.html
- これで木全体の要素数がkより大きくなったら根の要素をさよならして、次に小さいものを根に据えればいい。各タイミングの根を返せばよい。
- これを使ってヒープソートとかができるわけか。但し各ノードは別に順番とかにはなっていないらしい。

```python
import heapq

class KthLargest:
    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = nums
        heapq.heapify(self.heap) # リストをヒープに変換

        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heappush(self.nums,val)
        if len(self.nums) > self.k:
            heapq.heappop(self.nums)
        return self.nums[0]
```

## Step3 3回間違えずに書く、またRustで書く。

参考:
https://zenn.dev/icedpenguin/articles/26335afd26e98f

- これをきっかけにRustのheapの使い方を学べてうれしい。

```rust
use std::collections::BinaryHeap;
use std::cmp::Reverse; // Rustの最大ヒープを最小ヒープにするためにReverseを用いる。

struct KthLargest {
    k: usize,
    heap: BinaryHeap<Reverse<i32>>
}


/**
 * `&self` means the method takes an immutable reference.
 * If you need a mutable reference, change it to `&mut self` instead.
 */
impl KthLargest {

    fn new(k: i32, nums: Vec<i32>) -> Self {
        let mut result = Self{
            k: k as usize,
            heap: BinaryHeap::new()
        };
        for num in nums{
            result.heap.push(Reverse(num)); // Rustは最大ヒープだから、最小ヒープにするためにReverseを付ける
        }
        while result.heap.len() > result.k{
            result.heap.pop();
        }
        return result;
    }

    fn add(&mut self, val: i32) -> i32 {
        self.heap.push(Reverse(val));
        if self.heap.len() > self.k{
            self.heap.pop();
        }
        return self.heap.peek().unwrap().0; // peek() が返すのは &Reverse<i32>,Reverse構造体は1つの要素を持つタプルで定義されている。
    }
}

/**
 * Your KthLargest object will be instantiated and called as such:
 * let obj = KthLargest::new(k, nums);
 * let ret_1: i32 = obj.add(val);
 */
```

## Step4 レビュー後
