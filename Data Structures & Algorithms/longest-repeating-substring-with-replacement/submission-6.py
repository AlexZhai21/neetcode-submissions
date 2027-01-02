class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n= len(s)
        tracker = {} #track where the ks have been used, dictionary is at most 26 which means we have time compelxity of o(26) aka o(1) for any dictinoary oepration         l, r, ks = 0,0, k
        #other_let_count = current length - track[curr_let]
        l, r, ks = 0,0, k
        ans = 0
        curr_let = s[0]
        while r < n:
            # print(r)
            tracker[s[r]] = tracker.get(s[r], 0) + 1
            # print(tracker)
            curr_let = max(tracker, key = tracker.get)
            others = r - l + 1 - tracker[curr_let]
            while k - others < 0: #dont have enoguh ks to turn it into one thing, currenmtly not right yet its missing switching curr_let if the curent curr_let no logner
                
                tracker[s[l]] -= 1
                # print(f"hups {tracker}")
                l += 1
                curr_let = max(tracker, key = tracker.get)
                others = r - l + 1 - tracker[curr_let]
            ans = max(ans, r - l + 1)
            r += 1
        return ans



           


        