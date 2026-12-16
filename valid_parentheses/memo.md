# 20.Valid Parentheses(Pyhon3, Rust)

## Step1 自分で頑張る (7min.)

- 真っ先に思いついたのはスタック
- 最初、右側・左側括弧で別々の配列を用意していたが、対応関係を維持するために辞書にした
- すんなりテストは通ったがぱっと見そこまでめちゃきれいなコードではない気がしている。

```python
# 空間計算量 O(N)
# 時間計算量 O(N)
class Solution:
    def isValid(self, s: str) -> bool:
        # stackを作るかな
        stack = []
        parentheses = {"{":"}","[":"]","(":")"}

        for s_index in range(len(s)):
            if s[s_index] in parentheses:
                stack.append(s[s_index])
                continue
            elif s[s_index] in parentheses.values():
                if len(stack) == 0: # stackが空の時にpop()をするとエラーになるため
                    return False
                left_parentheses = stack.pop()
                if s[s_index] == parentheses[left_parentheses]:
                    continue
                else:
                    return False
        return len(stack) == 0
```

## Step2 コードを整理する、他の方のコードを見る

- 他のPRを多く拝見した。：
  - https://github.com/officermushroom-dotcom/leetcode_practice/pull/12/changes
  - https://github.com/mt2324/leetcode/pull/8/changes
  - https://github.com/KaoKao1233/LeetCodeArai60/pull/6/changes
  - https://github.com/lightbanana/leetcode/pull/5/changes
  - https://github.com/MA-yo-TA/leetcode/pull/7/changes

- スタックを使ってやるのが最適だったかもしれない。
- 今回の問題設定では括弧しか出てこないが、現状のコードでは括弧以外のものは出てきても無視するようになっている。
- ちょこちょこあった番兵について(https://docs.google.com/document/d/11HV35ADPo9QxJOpJQ24FcZvtvioli770WWdZZDaLOfg/edit?tab=t.0#heading=h.ns0bie22a6m)
  - 自分は現状if文で分けている。書いている最中にstackが空の時どうなるんだと思ったため場合分けをしておいた。番兵の発想はなかった。
  - stackの最初に何を入れておくのがふさわしいでしょうか。

## Step3 (間違えずに3回書ききる)

```rust
use std::collections::HashMap;

impl Solution {
    pub fn is_valid(s: String) -> bool {
        let vec_s : Vec<char> = s.chars().collect();
        let mut parentheses = HashMap::new();
        let mut stack : Vec<char> = Vec::new();

        parentheses.insert('{','}');
        parentheses.insert('[',']');
        parentheses.insert('(',')');

        for s_index in 0..vec_s.len(){
            if vec_s[s_index] == '{' || vec_s[s_index] == '[' ||vec_s[s_index] == '(' {
                stack.push(vec_s[s_index]);
            }
            else if vec_s[s_index] == '}' || vec_s[s_index] == ']' ||vec_s[s_index] == ')'{
                if stack.len() == 0{
                    return false;
                }
                if vec_s[s_index] == parentheses[&stack.pop().unwrap()]{
                    continue;
                }
                else{
                    return false;
                }
            }
        }
        return stack.len() == 0;

    }
}
```

- Rustでコードを書くのはやっぱり難しい。
- 左右括弧の判別のif文は、contains()で書こうと思ったが、複雑すぎてわからなくなったのでおとなしくこの形にした。
- またstack.pop()がOption<**T**>を取るとは知らなかったので学びになった。

## Step4 (レビュー後)

```python
# レビュー後のコード
class Solution:
    def isValid(self, s: str) -> bool:
        open_brackets = [] # データ構造の名前を書くよりは、中に何が入っているかが分かるようにした方がいい。
        parentheses = {'{': '}', '[': ']', '(': ')' }

        for c in s: # s_indexにしていたどs[s_index]という形でしか使わないからcでいいじゃんということで
            if c in parentheses:
                open_brackets.append(c)
                continue
            else: # elifにしていたが（今回の問題設定上括弧以外はないけれど）括弧じゃないものが出てきたときの動きは別で考える。(最初のほうにfor文判定やればいいけど今回はまあいいやということで。)
                if not open_brackets:
                    return False
                if c == parentheses[open_brackets.pop()]:
                    continue
                return False
        return len(open_brackets) == 0

```
