# 283. Move Zeroes (Python3, Rust)

## Step1 自分で頑張る

- 最初に思いついたのは、１つのポインタで前から０を探しに行き、見つけたら後ろに追加。見つけたらポインタは動かさず、見つからなかったらポインタを１つ後ろへ動かす。
- 但しこれだと、末尾の０の列があった時に無限ループに入る。
- 他にも対策をいろいろ施してみたが上手くいかない。

- 次に右、左にそれぞれポインタを置いて左のポインタが０を見つけたら右のポインタを交換することを考えた。だがこれだとほかの要素の順番は維持しなくてはならないという制限に引っかかる。わからないぞ。...

- それから５分くらい考えても分からないので他の方のPRで解法を見てとりあえずテストを通す。

- 参考:
  - https://github.com/Manato110/LeetCode-arai60/pull/55/changes

  なるほどこの手があったかという感じ。単純で分かりやすいが、参照先の方もおっしゃっているように遅い。(時間計算量O(N^2)、空間計算量O(1))

  ```python
  class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        zeroes_count = nums.count(0) # O(N)

        for nums_index in range(zeroes_count):
            nums.remove(0) # O(N)
            nums.append(0) # O(1)

        """
        Do not return anything, modify nums in-place instead.
        """
  ```

## Step2 コードを整理する、他の方のPRを見ていろいろ考える

- 参考：
  - https://github.com/tsadamor/Leetcode/pull/5/changes
  - https://github.com/kazuki-official/leetcode/blob/283-move-zeroes/memo.md

  two pointer。最初は共にインデックス０の場所に置く。速いほうのポインタで０でない要素を探しに行き、見つかったら非ゼロの要素を指す遅いほうのポインタとスワップする。

  ```python
  class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
      slow_index = 0

      for fast_index in range(len(nums)):
        if nums[fast_index] != 0:
          nums[slow_index], nums[fast_index] = nums[fast_index], nums[slow_index]
          slow_index += 1

  ```

  こっちのほうが速い。（時間計算量O(N), 空間計算量O(1)、というよりもこの問題自体が別の配列を作ることなく実装しなきゃいけないものだから空間計算量は入力によって変わらなくないか→と思ったけれど別に補助的に？使うならいいか...）

  **変数の命名について**
  - 自分はslow_index、fast_indexという名前の付け方をしたが、

  ```python
  slow = nums[0]
  for fast in nums:
  ```

  でいい。 -> fastはいいけどslowはよくないです。slowを次の要素へと動かすのがインデックスでないとめんどくさい。

  **fastはインデックスじゃないけれどslowはインデックス、みたいな書き方って統一性が無いでしょうか。**

  また自分はポインタの命名はfastとslow、またrightとleftという言葉を使って付けてしまうが、今回の拝見したPRにこの命名を使っているところはなかった。
  拝見した中でいろいろな命名があったが、自分ならこのままの名前、もしくはslow_indexを`next_to_non_zero`にしようかなと思った。

- https://github.com/Yuto729/leetcode/pull/58/changes

  二重for文の解法。ただちまちまと０と０ではない要素を交換しているため速くはなさそう。

  ```python
  class Solution:
    def moveZeroes(self, nums:list[int]) -> None:
      for left_index in range(len(nums) - 1):
        if nums[left_index] == 0:
          for right_index in range(left_index + 1, len(nums)):
            if nums[right_index] != 0:
              nums[left_index], nums[right_index] = nums[right_index], nums[left_index]
              break
  ```

  このくらいの気持ちのコードだったら自分も思いつきたかった。

- https://discord.com/channels/1084280443945353267/1235829049511903273/1276819880569602082

  このコードがピンとこなさすぎる(ジェネレータをもっと復習しないとなと思いました。)

## Step3 5分以内に３回書く

two pointerで３回５分以内に一発で書く。

Rustで以下のような書き方ができないことを初めて知った。確かにRustさんがいかにも許してくれなさそうな書き方かもしれない。

```rust
nums[fast_index], nums[slow_index] = nums[slow_index], nums[fast_index]
```

ベクタ内の要素の交換について、所有権のせいで困ったので調べてみると、swap()メソッドなるものがあるらしい。便利。（時間計算量O(1)）

```rust
impl Solution {
    pub fn move_zeroes(nums: &mut Vec<i32>) {
        let mut slow_index : usize = 0;

        for fast_index in 0..nums.len(){
            if nums[fast_index] != 0{
                nums.swap(fast_index, slow_index);
                slow_index += 1;
            }
        }
    }
}
```

## Step4 レビュー後
