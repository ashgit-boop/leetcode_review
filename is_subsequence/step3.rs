impl Solution {
    pub fn is_subsequence(s: String, t: String) -> bool {
        let mut s_index: usize = 0;
        let mut t_index: usize = 0;
        // 文字列の文字を簡単にインデックスアクセスできるようにベクタに変換しておく
        let mut s_slice: Vec<char> = s.chars().collect();
        let mut t_slice: Vec<char> = t.chars().collect();

        while s_index < s.len() && t_index < t.len() {
            //if s.chars().nth(s_index) == t.chars().nth(t_index){ // nth()はO(N)かかる
            if s_slice[s_index] == t_slice[t_index] {
                s_index += 1;
                t_index += 1;
                continue;
            }
            t_index += 1;
        }
        if s_index == s.len() {
            return true;
        }
        return false;
    }
}
