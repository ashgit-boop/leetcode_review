// O(N)で求める
use std::collections::HashMap;

impl Solution {
    pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
        let mut num_to_index = HashMap::new();
        let mut index: usize = 0;
        let mut value: i32 = 0;
        let mut complement: i32 = 0;

        for (index, value) in nums.into_iter().enumerate() {
            complement = target - value;
            if let Some(complement_index) = num_to_index.get(&complement) {
                return vec![index as i32, *complement_index as i32];
            }
            num_to_index.insert(value, index);
        }
        return vec![];
    }
}
