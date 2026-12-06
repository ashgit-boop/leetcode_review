# First_Unique_Character_in_a_String(Python)

## 考えたこと

## Step1(21min)

- 空文字入力はありうる？-> ありえなかった
- 普通に二重for文？(ほかに良いのが今は思いつかなかった)
- O(n^2)になっています...

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:

        #visited = []ではなくseenにしたほうがニュアンスが合致する
        visited = []

        # len(s)==1の時はforに入らない
        if len(s) == 1:
             return 0

        # 書くならhead_indexでフルスペルで書く。left,rightもある
        for head_idx in range(len(s)-1):

            if s[head_idx] in visited:
                visited.append(s[head_idx])
                continue

            visited.append(s[head_idx])

            for tail_idx in range(head_idx+1,len(s)):

                if s[head_idx] == s[tail_idx]:
                    break

                # tail_idxが文字列の最後まで来た-> head_idxと同じ文字はなかった
                elif tail_idx == len(s)-1:
                    return head_idx

        # 最後の一文字も拾ってあげる
        if s[head_idx+1] not in visited:
            return head_idx + 1

        return -1

```

## Step2(見やすく体裁を整える)

### - 見やすく体裁を整える、というのは具体的にはどんなことをするのでしょうか？コメントなどはStep1の時点でメモ程度にコード中に書いてしまうのですが、変数の表記を見直す、というようなことですか？

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:

        visited = []

        # len(s)==1の時はforに入らない
        if len(s) == 1:
            return 0

        # head_idxは今１つしか含まれていないか確認しているsの文字のインデックスを表す
        for head_idx in range(len(s)-1):

            # Step3を書いていて思った：このif文の中のvisited.append(s[head_idx])は要らないな
            # -> 一気にMemoryとRuntimeの成績が上がった。
            if s[head_idx] in visited:
                visited.append(s[head_idx])
                continue

            visited.append(s[head_idx])

            # tail_idxはhead_idxに対して同じ文字が無いかを比較するための文字列中の文字のインデックスを表す
            for tail_idx in range(head_idx+1,len(s)):

                if s[head_idx] == s[tail_idx]:
                    break

                # tail_idxが文字列の最後まで来た-> head_idxと同じ文字はなかった
                elif tail_idx == len(s)-1:
                    return head_idx

        # 最後の一文字も拾ってあげる
        if s[head_idx+1] not in visited:
            return head_idx + 1

        return -1
```

## Step3(頑張って10分以内にノーミスで書く)

- 気が付かなかったいらない処理に気が付いた。これをStep2の時に気が付くべきだったのか。
- 他の解法を見ると、文字数のカウントを使ってO(n)でやっているものがある。
- PythonのCount()は、生成するときはO(n)だが検索するときはO(1)らしい。(というより辞書でいい)

## 辞書を使って(作って)やってみる

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:

        char_cnt_dict = {}

        for ch in s:

            if ch not in char_cnt_dict:
                char_cnt_dict[ch] = 1
                continue

            char_cnt_dict[ch] += 1

        for idx,ch in enumerate(s):
            if char_cnt_dict[ch] == 1:
                return idx

        return -1

```

- ### こっちのほうがO(n)なのに、Step3.pyのほうが少し速いRuntime判定が出るのはなぜでしょうか？

## Rustで書いてみた

```rust
impl Solution {
    pub fn first_uniq_char(s: String) -> i32 {

        let mut head_idx : usize;
        let mut tail_idx : usize;

        let mut visited : Vec<&str> = Vec::new();

        for head_idx in 0..s.len()-1{

            if  !visited.contains(&&s[head_idx..head_idx+1]){
                visited.push(&s[head_idx..head_idx + 1]);
            }

            else{
                continue;
            }

            for tail_idx in head_idx+1..s.len(){

                if s[head_idx..head_idx+1] == s[tail_idx..tail_idx+1]{
                    break;
                }

                if tail_idx ==  s.len()-1{
                    return head_idx as i32;
                }
            }

        }

        if !visited.contains(&&s[s.len()-1..s.len()]){
            return s.len() as i32 -1
        }
        return -1;
    }
}
```

- ### Rustは文法がまだ怪しいところがたくさんあります。学習方法等アドバイスいただけると幸いです。
