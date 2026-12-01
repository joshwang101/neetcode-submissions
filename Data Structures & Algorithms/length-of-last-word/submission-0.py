class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        list_ = s.split()
        print(list_)
        return len(list_[-1])