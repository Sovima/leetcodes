class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        len_s = len(s)
        curr_str = ""
        for i in words:
            curr_str += i
            if len(curr_str) == len_s:
                return curr_str == s
            elif len(curr_str) > len_s:
                return False
        return False


        
