impl Solution {
    pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
        let mut head_idx: usize;
        let mut tail_idx: usize;

        for head_idx in 0..nums.len() - 1 {
            for tail_idx in head_idx + 1..nums.len() {
                if nums[head_idx] + nums[tail_idx] == target {
                    return vec![head_idx as i32, tail_idx as i32];
                }
            }
        }
        return vec![]; // これが無いとテストに通らない
    }
}
