# 35.Search Insert Position (Python3, Rust)

## Step1 自分でとりあえず頑張る

- この前やった703.Kth_Largest_Element_in_a_Stream(https://github.com/ashgit-boop/leetcode_review/pull/6) で知ったbisectが使えそうだと思った。

- ３行。(時間計算量O(N)、空間計算量O(1))

  -> 問題文に`You must write an algorithm with O(log n) runtime complexity.`と書いてある。if文の条件が最悪O(N)なので計算量はO(N)としているが、bisect自体はO(logN)である。これはひょっとするとルール違反か...?

```python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        # にぶたんをつかうか... -> 標準ライブラリのにぶたんを使ってもいいよね...?
        if target in nums:
            return nums.index(target)
        return bisect_right(nums,target)
```

- あとほかに思いつくのはfor文で確かめていく方法(どう見てもO(N)なので不採用です)

```python
# 不採用コード
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        if target <= nums[0]:
            return 0
        for nums_index in range(1,len(nums)):
            if nums[nums_index] == target:
                return nums_index
            if target < nums[nums_index]:
                return nums_index
        return len(nums)

```

## Step2 コードを整理、他の方のPRを見る

- 他の方たちのPRを読んで、にぶたんをちゃんと書かずにbisectに逃げたことを反省。
- in とかを使わないでちゃんとにぶたんで書ききるべきだった。
- 大学1年生の時に授業で見たことがあり議論した覚えのあるにぶたんを書く。他のPRを拝見すると色々な流儀（？）がありそうだが、見やすくアルゴリズム的に問題なければいいか。→あとに続く

```python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left_index = 0
        right_index = len(nums) - 1
        middle_index = (left_index + right_index) // 2

        while left_index <= right_index:
            if nums[middle_index] <= target:
                left_index = middle_index + 1
            if target <= nums[middle_index]:
                right_index = middle_index - 1
            middle_index = (left_index + right_index) // 2

        if left_index == right_index + 1: # left_indexとright_indexが隣り合って止まった時（targetが見つからなかった）
            if nums[middle_index] < target:
                return left_index
            else:
                return right_index + 1 # 後から気が付きました。これってつまりleft
        else: # left_index == left_index + 2の時、その真ん中がmiddle_index(==targetのいるインデックス)
            return middle_index

```

- 久々だったのでiPadで手書きしながら書いた。普通に３０分くらいかかってしまった。
- `right_index < left_idnex`になるまで`while`のループを回す。
- `right_index < left_index`になった後、
  - `left_index == right_index + 1`になった時

    `target`は見つからなかった。
    - もし現在の`middle_index`にある要素よりも`target`が大きかったら、その右側に`target`を挿入したいので、`left_index`を返す。
    - そうでなかったら (= `middle_index`にある要素よりも`target`が小さかったら)その左側に`target`を挿入したいので、`right_index - 1`を返す。

  - もしそうでなければ (= `left_index == right_index + 2`だったら)(またこれ以上`left_index`と`right_index`の差が広がっていることはない。)

    `middle_index == (left_index + right_index) // 2`に`target`が存在しているから`middle_index`を返す。

- 停止性について：各ループにおいて、必ず`left_index = middle_index + 1`または`right_index = middle_index - 1`の最低でもどちらかが実行される。`left_index`と`right_index`の値はそのほかの場所では変わらないため、二変数の値の差は着実に縮まり、いつか`right_index < left_index`となり`while`から抜ける。そのためこのコードは停止する。
- かなりギリギリで回っているような気がしなくもないが、`while`の中の`if`(elifではない)の条件の不等式に等号が入ることがポイント。(そもそも等号が無いと`while`から抜けられないこともあるが)これによって`target`が存在するとき、`while`を抜けた後に`left_index`と`right_index`の間に`middle_indx`が存在することになる。

- 参考：
  - https://github.com/skypenguins/coding-practice/pull/12/changes
    - 配列をスライスしていくっていう発想はなかった...面白いとは思うがにぶたんのコードを見たことがあるーという側からだと違和感がある。ソフトウェアエンジニアの方から見てもおそらく違和感。
    - だが以下のコード（正答(?)らしい...）は自分の書いたものよりずっとシンプルに見える

    ```python
    class Solution:
        def searchInsert(self, nums: List[int], target: int) -> int:
            left = 0
            right = len(nums) - 1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    return mid
                elif nums[mid] > target:
                    right = mid - 1
                else:
                    left = mid + 1

            return left
    ```

    - これを見てしまうとおそらくほかのにぶたんを見てもこれがベストに見えてしまうと思う。

    - `if`の条件式に等号を入れるのがポイントとか言ってしまったがこちらでは入れていない

  - https://discordapp.com/channels/1084280443945353267/1084283898617417748/1282392271643345007
  - https://github.com/y0y0y0-coding/coding-practice/pull/10/changes

  ```python
  class Solution:
      def searchInsert(self, nums:list[int], target: int) -> int:
          left = 0
          right = len(nums) - 1

          while left != right:
              if nums[left] < target < nums[right]:
                  return right

              mid = (left + right) // 2
              if target == nums[mid]:
                  return mid
              if  target < nums[mid]:
                  right = mid
              else:
                  left = mid
  ```

  - このコードを上から見ていってまず思ったのが、`while`の条件式が疑問に思った。必ず`right == left`となることがあるのか。（無限ループにならないか不安）
  - `left`と`right`が隣り合うことで`mid`がずっと`left`に一致することがありそう。
  - `if nums[left] < target < nums[right]:　return right`について、targetが`left`と`right`に隣り合って挟まっているということかもしれないが、`nums[mid] == target`でいいのでは。(~~といいながら自分は途中returnすら書いていない~~)

  - https://github.com/colorbox/leetcode/pull/53/changes
  - https://github.com/rimokem/arai60/pull/41/changes
    - https://github.com/seal-azarashi/leetcode/pull/38#discussion_r1837422519

    - 一通りいろいろなPRや資料を拝見して改めて自分のコードを見ると、`left_index`と`right_index`が何を示しているのかの理解が怪しいのではと思った。自分の理解している（と思う）にぶたんは、（とりあえず数字の配列について）

    「昇順もしくは降順に要素が並んだ配列について、最初の要素と最後の要素を指すポインタを置き、その真ん中の要素を指すポインタも用意する。その真ん中の要素と目的の値の大小を比べて、左右のポインタをそれに応じて動かすことにより探索範囲を半分にしていく。」

    である。だからお気持ち的には`left_index`と`right_index`が`while`で動いている間は、もし`target`が配列の中に存在するのであれば`target`にはずっとこの２インデックスの範囲内（開区間や閉区間はどっちでもいいがこの場合は閉区間内）にいて欲しい。だが今のままだと`nums[middle_index] == target`だったときには`target`はその範囲外に出る。だから`if nums[middle_index] == target: return middle_index`とする方がいいように私は思った。

    →大学の授業資料を見てみたらこのearly return がなかった...

## Step3 ３回５分以内に一発で書く

- とりあえず自分が書いたコードの修正版:
- 今回early return を入れたので`while`内の2,3個目の`if`条件の中に等号を入れても入れなくてもいい。

```python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left_index = 0
        right_index = len(nums) - 1
        middle_index = (left_index + right_index) // 2

        while left_index <= right_index:
            if nums[middle_index] == target:
                return middle_index
            if nums[middle_index] <= target:
                left_index = middle_index + 1
            if target <= nums[middle_index]:
                right_index = middle_index - 1
            middle_index = (left_index + right_index) // 2

        return left_index
```

### Rustのコード

- `isize`なるものを初めて知った。
- `usize`のままだと非負値しか扱えないが、それだと`middle_index`が０の時、`right_index = middle_index - 1`の計算をして`right_index`が-1になった時にオーバーフローする。`right_index`が巨大な値になりwhile文を抜けずに配列アクセスすると`out of index`を食らう。だからisizeにしておいて、配列アクセスの際には`as usize`でお願いする。

```rust
impl Solution {
    pub fn search_insert(nums: Vec<i32>, target: i32) -> i32 {
        let mut left_index : isize = 0;
        let mut right_index : isize = nums.len() as isize - 1;
        let mut middle_index : isize ;

        while left_index <= right_index {
            middle_index = (left_index + right_index) / 2;
            if nums[middle_index as usize] == target{
                return middle_index as i32;
            }
            if nums[middle_index as usize] < target{
                left_index = middle_index + 1;
            }
            if nums[middle_index as usize] > target{
                right_index = middle_index - 1;
            }
        }
        return left_index as i32;
    }
}
```

## Step4 レビュー後
