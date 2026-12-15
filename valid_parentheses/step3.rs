use std::collections::HashMap;

impl Solution {
    pub fn is_valid(s: String) -> bool {
        let vec_s: Vec<char> = s.chars().collect();
        let mut parentheses = HashMap::new();
        let mut stack: Vec<char> = Vec::new();

        parentheses.insert('{', '}');
        parentheses.insert('[', ']');
        parentheses.insert('(', ')');

        for s_index in 0..vec_s.len() {
            if vec_s[s_index] == '{' || vec_s[s_index] == '[' || vec_s[s_index] == '(' {
                stack.push(vec_s[s_index]);
            } else if vec_s[s_index] == '}' || vec_s[s_index] == ']' || vec_s[s_index] == ')' {
                if stack.len() == 0 {
                    return false;
                }
                if vec_s[s_index] == parentheses[&stack.pop().unwrap()] {
                    continue;
                } else {
                    return false;
                }
            }
        }
        return stack.len() == 0;
    }
}
