class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        chars_s = {}
        chars_t = {}

        for c in s:
            if c not in chars_s:
                chars_s[c] = 1
            chars_s[c] += 1
        
        for c in t:
            if c not in chars_t:
                chars_t[c] = 1
            chars_t[c] += 1

        return chars_s == chars_t