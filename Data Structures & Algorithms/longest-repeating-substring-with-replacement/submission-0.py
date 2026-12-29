from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        count = defaultdict(int)
        res, maxC = 0, 0

        for right in range(len(s)):
            count[s[right]] += 1
            maxC = max(maxC, count[s[right]])

            while (right - left + 1 - maxC) > k: # if len of window - highest frequency char > k (not valid window)
                count[s[left]] -= 1
                left += 1
            
            res = max(res, right - left + 1)
        return res





        