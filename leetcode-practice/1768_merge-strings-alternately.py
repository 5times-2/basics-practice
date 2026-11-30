# ============================================================
# Attempt 1
# ============================================================
class Solution1:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        x = 0
        ans = ""
        length = 0

        if len(word1) < len(word2):
            length = len(word1)
        else:
            length = len(word2)

        for c in range(length):
            ans += word1[x]
            ans += word2[x]
            x += 1

        if len(word1) < len(word2):
            ans += word2[x:]
        else:
            ans += word1[x:]      

        return ans
# ============================================================
# Attempt 2
# ============================================================
