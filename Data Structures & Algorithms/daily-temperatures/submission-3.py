class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        der_stack = []
        for i in range(len(temperatures)):
           
            while der_stack and temperatures[i] > der_stack[-1][0]:
                result[der_stack[-1][1]] = i - der_stack[-1][1]
                der_stack.pop()


         
            der_stack.append((temperatures[i], i))
        return result
    


        