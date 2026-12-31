class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}
        for s in strs:
            key = [0] * 26
            for i in s:
                key[ord(i) - ord('a')] += 1
      
            joined_key = tuple(key)
            if joined_key in ans:
                ans[joined_key].append(s)
            else:
                ans[joined_key] = [s]
            
        to_ret =[]
        for a in ans:
            to_ret.append(ans[a])
        return to_ret
            

        