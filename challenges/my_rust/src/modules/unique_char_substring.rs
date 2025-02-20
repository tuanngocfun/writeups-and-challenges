pub struct Solution;

impl Solution {
    pub fn has_special_substring(s: String, k: i32) -> bool {
        if k < 1 {
            return false;
        }
        let k = k as usize;
        
        let chars: Vec<char> = s.chars().collect();
        let n = chars.len();
        
        if k > n {
            return false;
        }
        
        for i in 0..=n.saturating_sub(k) {
            // Check if all characters in the substring are the same
            if chars[i..i + k].iter().all(|&c| c == chars[i]) {
                // Check boundary conditions
                if (i == 0 || chars[i - 1] != chars[i]) && (i + k == n || chars[i + k] != chars[i]) {
                    return true;
                }
            }
        }
        false
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    
    #[test]
    fn test_has_special_substring() {
        assert_eq!(Solution::has_special_substring("aaabaaa".to_string(), 3), true);
        assert_eq!(Solution::has_special_substring("abc".to_string(), 2), false);
        assert_eq!(Solution::has_special_substring("aabaa".to_string(), 2), true);
        assert_eq!(Solution::has_special_substring("aaaa".to_string(), 2), false);
        assert_eq!(Solution::has_special_substring("abba".to_string(), 2), true);
    }
}

