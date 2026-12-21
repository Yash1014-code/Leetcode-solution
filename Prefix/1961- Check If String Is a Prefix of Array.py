class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n = len(words)
        st = ""
        for num in words:
            st += num
            if st == s:
                return True
            if len(st) >= len(s):
                return False
        return False            
