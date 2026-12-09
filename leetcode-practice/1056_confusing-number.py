class Solution:
    def confusingNumber(self, n: int) -> bool:
        ans = []

        for i in map(int, str(n)):
            if i == 2 or i == 3 or i == 4 or i == 5 or i == 7:
                return False
            if i == 0 or i == 1 or i == 8:
                ans.append(i)
            if i == 6:
                ans.append(9)
            if i == 9:
                ans.append(6)

        # 這裡的 reversed()不能單獨一行，它提供的是一個從尾往頭讀取的“方式”。想像成是仲介。
        # map(x, y) 可以想成是「對y每個元素施以x函式」
        output = "".join(map(str, reversed(ans)))

        if output == str(n):
            return False
        else:
            return True