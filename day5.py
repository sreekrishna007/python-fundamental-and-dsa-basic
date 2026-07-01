# # Valid Parentheses
# # leet code 20
# class Solution:
#     def isValid(self, s):
#         stack = []
#         bracket_map = {')': '(', ']': '[', '}': '{'}

#         for char in s:
#             if char in bracket_map.values():
#                 stack.append(char)

#             elif char in bracket_map:
#              if not stack or stack[-1] != bracket_map[char]:
#                     return False
#                 stack.pop()

#         return len(stack) == 0
# obj = Solution()
# s = "()"
# print(s, "->", obj.isValid(s))
# s = "()[]{}"
# print(s, "->", obj.isValid(s))
# s = "(]"
# print(s, "->", obj.isValid(s))
# s = "([)]"
# print(s, "->", obj.isValid(s))
# s = "{[]}"
# print(s, "->", obj.isValid(s))

##Implement Queue using stacks
## leet code 232
class MyQueue:
    def __init__(self):
        self.s1 = []
        self.s2 = []

    def push(self, x):
        while self.s1:
            self.s2.append(self.s1.pop())

        self.s1.append(x)

        while self.s2:
            self.s1.append(self.s2.pop())

    def pop(self):
        return self.s1.pop()

    def peek(self):
        return self.s1[-1]

    def empty(self):
        return not self.s1
q = MyQueue()

# Input elements
q.push(5)
q.push(10)
q.push(15)

# Display results
print("Front element:", q.peek())
print("Removed element:", q.pop())
print("Front element after pop:", q.peek())
print("Is queue empty?", q.empty())

## Daily Temperatures
## 739
class Solution(object):
    def dailyTemperatures(self, temperatures):
        answer = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][0]:
                stack_last = stack.pop()
                answer[stack_last[1]] = i - stack_last[1]

            stack.append((temperatures[i], i))

        return answer
obj = Solution()
temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
result = obj.dailyTemperatures(temperatures)
print("Input:", temperatures)
print("Output:", result)