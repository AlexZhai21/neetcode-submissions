class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        tracker = {}
        ans = 0
        n = len(s)
        l = 0
        for r in range(n):
            if s[r] in tracker and tracker[s[r]] > 0:
                while tracker[s[r]] > 0:
                    tracker[s[l]] -= 1
                    l += 1
            tracker[s[r]] = tracker.get(s[r], 0) + 1
            ans = max(r- l + 1, ans)
        return ans


        