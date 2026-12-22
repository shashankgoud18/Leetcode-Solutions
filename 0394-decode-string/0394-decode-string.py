class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack = []
        current_string = ""
        curr_num = 0
        n = len(s)
        for i in range(n):
            if s[i].isdigit():
                curr_num = curr_num*10 + int(s[i])
                continue
            if s[i] == "[":
                stack.append((current_string, curr_num))
                current_string = ""
                curr_num = 0
            if s[i] == "]":
                prev_string, num = stack.pop()
                current_string = prev_string + (current_string*num)
            if s[i].isalpha():
                current_string += s[i]
           
        return current_string