struct Solution {}

impl Solution {
    pub fn search_insert(nums: Vec<i32>, target: i32) -> i32 {
        let mut left_index: isize = 0;
        let mut right_index: isize = nums.len() as isize - 1;
        let mut middle_index: isize;

        while left_index <= right_index {
            middle_index = (left_index + right_index) / 2;
            if nums[middle_index as usize] == target {
                return middle_index as i32;
            }
            if nums[middle_index as usize] < target {
                left_index = middle_index + 1;
            }
            if nums[middle_index as usize] > target {
                right_index = middle_index - 1;
            }
        }
        return left_index as i32;
    }
}
