class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        longest_list = set()
        left, right = 0, 0 
        while right < len(s):
            while s[right] in longest_list:
                longest_list.remove(s[left])
                left +=1 
            longest_list.add(s[right])
            length = max(length, right-left+1)
            right +=1 
        return length 
  

# a b c d b 
        