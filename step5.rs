// HashMapを使う

use std::collections::HashMap;

impl Solution {
    pub fn first_uniq_char(s: String) -> i32 {
        let mut char_to_count = HashMap::new();

        for ch in s.chars() {
            // entry(ch)はchに結びついた値が存在するかを表すEntry型を返す。
            // これに対してor_insert()は、その値が存在すればその可変参照を返し、なければ代わりに０を入れておく
            let char_count = char_to_count.entry(ch).or_insert(0);
            *char_count += 1;
        }

        for (index, ch) in s.chars().enumerate() {
            // HashMap.get()は参照を受け取り、Option<&T>を返す。
            if let Some(count) = char_to_count.get(&ch) {
                // *を付けるのを忘れがち
                if *count == 1 {
                    return index as i32;
                }
            }
        }
        return -1;
    }
}
