# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        #bfs..?
        ans = [[]]
        if not root:
            return []
        queue = deque([(root, 0)])
        while queue:
            curr = queue.popleft()
            if curr[1] == len(ans) - 1:
                ans[curr[1]].append(curr[0].val)
            else:
                ans.append([curr[0].val])
        
            if curr[0].left:
                queue.append((curr[0].left, curr[1] + 1))
            if curr[0].right:
                queue.append((curr[0].right, curr[1] + 1))
        
        return ans