class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")":"(", "]":"[" , "}":"{"}
        stack = []

        # for every opening bracket - push into stack and for every closing - pop last
        for i in s:
            if i in "([{": #any of the opening bracket
                stack.append(i)
            elif not stack or stack.pop() != pairs[i]:
                # compare the top of the stack against pairs[i] what to do when they dont match
                # NOT STACK ---> IS STACK EMPTY
                return False
        return not stack    