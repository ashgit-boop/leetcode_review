# 392-Is_Subsequence(Python3,Rust)

## Step1(20min.)

- ### 最初は文字列ｓの文字の順番も一致している必要があることを見逃していた（でないと簡単すぎる）
- ### 二重for文で丁寧に探していく方針(但し内側のfor文の開始indexは工夫できそう)
  →でも違う方法が出てきそうで出てこないむずむず感のまま突入
- ### s,tのが空文字の可能性がある。→ 例外処理を考えるのがちょっと面倒 → もう少しきれいな方法あるかな...
- ### 変数名はなるべく省かない

```python
# 時間計算量O(NM)、空間計算量O(1)(N,Mはs,tの長さ)
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        t_start_index = 0

        if len(t) == 0 :
            if len(s) == 0:
                return True
            return False


        for s_index in range(len(s)):
            for t_index in range(t_start_index,len(t)):
                # 見つかった
                if s[s_index] == t[t_index]:
                    t_start_index = t_index+1
                    # もしsの最後の文字まで見てtの中にも見つかっていたら
                    if s_index == len(s)-1:
                        return True
                    break
                if t_index == len(t)-1:
                    return False

            if t_index == len(t)-1:
                return False
        # このTrueはlen(t)!=0 and len(s)==0の時に返される
        return True
```

## Step2(読みやすくなるか、改善できるところはあるか、他の人のコードを見てみる)

- ### 参考：
  - https://github.com/Manato110/LeetCode-arai60/pull/58/changes
    → two pointer -https://github.com/Yuto729/leetcode/pull/61/changes
    → 正規表現!

```python
### two pointerで書いてみる

## 自分が最初に書きたいと思っていたもののイメージはこちらに近い

# sとtを順番に走査し、現在見ているs,t内の文字のインデックスを保持
# s,tの今見ている文字が一致するたびにsとtのインデックスをインクリメント
# t_indexは一致しなかったときもインクリメント
# どちらかのインデックスがその文字列長に到達したら、sのインデックスがsの長さと一致するかを確かめる
# 時間計算量O(N)、空間計算量O(1)(Nはtの長さ)

class Solution:
    def isSubsequence(self, s: str, t: str)-> bool:
        s_index = 0
        t_index = 0

        while s_index < len(s) and t_index < len(t):
            if s[s_index] == t[t_index]:
                s_index += 1
                t_index += 1
                continue
            t_index += 1

        if s_index == len(s):
            return True
        return False


```

```python
### 正規表現
# 思いもしなかった...
# sの文字列の各文字の間に.*を挟み込んでやれば正規表現検索ができる
# 但しこれは文字列が長くなるほどにバックトラックが起きて遅くなる(Runtime Exceededでした。)
# 短い文字列で確定の時（なんて時はあるのか）はこれがエレガントに見える。
# やはり定石はtwo-pointerかと思う。
# 時間計算量O(2^N)以上 、空間計算量O(M)(Nはsの長さ、Mはtの長さ)

import re # 正規表現のライブラリ

class Solution:
    def isSubsequence(self,s:str,t:str) -> bool:
        pattern = ""

        for ch in s:
            pattern += ".*" + re.escape(ch) # re.escape()は特殊文字が来た時にその文字をただの文字として扱うためのメソッド

        return re.search(pattern,t) is not None

```

## Step3(何も見ずに３回５分以内に書く)

- two　pointerで書いた。ノーミスで書けた。
- 以下Rustのコード

```rust
impl Solution {
    pub fn is_subsequence(s: String, t: String) -> bool {
        let mut s_index : usize = 0;
        let mut t_index : usize = 0;
        // 文字列の文字を簡単にインデックスアクセスできるようにベクタに変換しておく
        let mut s_slice : Vec<char> = s.chars().collect();
        let mut t_slice : Vec<char> = t.chars().collect();

        while s_index < s.len() && t_index < t.len(){
            //if s.chars().nth(s_index) == t.chars().nth(t_index){ // nth()はO(N)かかる
            if s_slice[s_index] == t_slice[t_index]{
                s_index += 1;
                t_index += 1;
                continue;
            }
            t_index += 1;
        }
        if s_index == s.len(){
            return true;
        }
        return false;
    }
}
```

## Step4 レビュー後に書き直す

```python
# レビューをいただいた後の最終版
# two pointerで

## 直したこと
# 二項演算子の左右の空白は統一すること
# 最後のreturnをシンプルにすること
# : の前に空白は空けないこと
# (このコードでは使わないが),の後は空白を入れる

class Solution:
    def isSubseqence(self, s: str, t: str) -> bool:
        s_index = 0
        t_index = 0

        while s_index < len(s) and t_index < len(t):
            if s[s_index] == t[t_index]:
                s_index += 1
                t_index += 1
                continue
            t_index += 1

        return s_index == len(s)
```
