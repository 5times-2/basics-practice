class Solution:
    def buddyStrings(self, s: str, goal: str) -> bool:
        # 1. 判斷兩個字串長度是否相等，若不相等則回傳 False。
        if len(s) != len(goal):
            return False

        # 2. 判斷兩個字串是否相等，若相等則檢查 s 是否有重複的字元，若有則回傳 True，否則回傳 False。
        # 因為若 s 與 goal 相等，則只能透過交換相同的字元來達成目標。
        if s == goal:
            return len(set(s)) < len(s)

        # 3. 接著處理不相等的情況，先找出 s 與 goal 不同的字元位置。
        diff = []

        for c in range(len(s)):
            if s[c] != goal[c]:
                diff.append(c)
        
        # 3.1 若不同的字元數量不等於 2，則回傳 False，
        # 因為只能透過交換兩個字元來達成目標。
        if len(diff) != 2:
            return False

        # 3.2 若不同的字元數量等於 2，則檢查 s 與 goal 在這兩個位置的字元是否可以交換達成目標。
        # 因為仍可能會有其他字元不相等的情況，若交換後仍無法達成目標則回傳 False。
        i, j = diff

        return s[i] == goal[j] and s[j] == goal[i]
