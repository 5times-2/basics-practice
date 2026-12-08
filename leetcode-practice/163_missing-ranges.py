# ============================================================
# Attempt 1
# ============================================================
class Solution:
    def findMissingRanges(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        a1 = 0
        a2 = 0
        ans = []
        record = 0

        # 檢查是否存在 nums 裡的數字只有一個，且該數字等於 lower 與 upper。此情況應回傳空陣列。
        if len(nums) == 1 and nums[0] == lower and lower == upper:
            return []
        # 檢查是否存在 nums 裡面沒有數字。此情況應回傳 lower 與 upper 的範圍。
        elif len(nums) == 0:
            # 這裡需使用 append() 方法將 [lower, upper] 加入 ans 陣列中。因為回傳答案應該要是一個二維陣列。
            ans.append([lower, upper])
            return ans
        # 檢查是否存在 nums 裡的數字只有一個，且該數字等於 lower 或 upper。此情況應回傳缺少的範圍。
        elif len(nums) == 1 and nums[0] == lower:
            if nums[0] + 1 == upper:
                ans.append([upper, upper])
                return ans
            else:
                ans.append([lower + 1, upper])
                return ans
        elif len(nums) == 1 and nums[0] == upper:
            if nums[0] - 1 == lower:
                ans.append([lower, lower])
                return ans
            else:
                ans.append([lower, upper - 1])
                return ans

        # 在 for 迴圈開始前，先檢查 nums[0] 與 lower 是否相等，若不相等則將缺少的範圍加入 ans 陣列中。（相等則跳過）
        if (lower != nums[0]):
            ans.append([lower, nums[0] - 1])
        
        # 開始 for 迴圈，檢查 nums 裡的數字是否連續，若不連續則將缺少的範圍加入 ans 陣列中。    
        # range() 從0開始計至倒數前一個數，len() 則從1開始計。
        for c in range(len(nums)):
            # 1. 先檢查 nums[c] 是否為最後一個數字，若是則跳脫迴圈。
            # 上層 if 先被執行，剩下 elif 就會被跳過。
            if (c == (len(nums) - 1)):
                break   # 這裡的break會跳脫迴圈（這裡是For迴圈）
            # 2. 檢查 nums[c] 與 nums[c + 1] 是否連續，若連續則將 record 加1。
            # 此 record 會在最後用於判斷整個 nums 是否連續，若連續則回傳 [lower, upper]。
            elif (nums[c] + 1) == nums[c + 1]:  # else if 要寫 elif
                record += 1
            # 3. 檢查 nums[c] 與 nums[c + 1] 是否存在不連續，若不連續則將缺少的範圍加入 ans 陣列中。
            elif ((nums[c] + 1) != (nums[c + 1])):
                a1 = nums[c] + 1
                a2 = nums[c + 1] - 1
                ans.append([a1, a2])    # Python List 裏可以存無限多個 List
    
        # 在 for 迴圈結束後，先檢查 nums[-1] 與 upper 是否相等，若不相等則將缺少的範圍加入 ans 陣列中。（相等則跳過）    
        if (upper != nums[-1]):
            ans.append([nums[-1] + 1, upper])

        # 最後檢查 record 是否等於 nums 的長度，若等於則回傳 [lower, upper]，否則回傳 ans。
        if record == len(nums):
            ans.append([lower, upper])
            return ans
        else:
            return ans

# ============================================================
# Attempt 2
# ============================================================
# 根據 Attempt 1 的程式碼，將其簡化成更精簡的版本，發現自己其實不需要record這個變數。

class Solution:
    def findMissingRanges(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        a1 = 0
        a2 = 0
        ans = []

        # 檢查是否存在 nums 裡的數字只有一個，且該數字等於 lower 與 upper。此情況應回傳空陣列。
        if len(nums) == 1 and nums[0] == lower and lower == upper:
            return []
        # 檢查是否存在 nums 裡面沒有數字。此情況應回傳 lower 與 upper 的範圍。
        elif len(nums) == 0:
            # 這裡需使用 append() 方法將 [lower, upper] 加入 ans 陣列中。因為回傳答案應該要是一個二維陣列。
            ans.append([lower, upper])
            return ans
        # 檢查是否存在 nums 裡的數字只有一個，且該數字等於 lower 或 upper。此情況應回傳缺少的範圍。
        elif len(nums) == 1 and nums[0] == lower:
            if nums[0] + 1 == upper:
                ans.append([upper, upper])
                return ans
            else:
                ans.append([lower + 1, upper])
                return ans
        elif len(nums) == 1 and nums[0] == upper:
            if nums[0] - 1 == lower:
                ans.append([lower, lower])
                return ans
            else:
                ans.append([lower, upper - 1])
                return ans

        # 在 for 迴圈開始前，先檢查 nums[0] 與 lower 是否相等，若不相等則將缺少的範圍加入 ans 陣列中。（相等則跳過）
        if (lower != nums[0]):
            ans.append([lower, nums[0] - 1])
        
        # 開始 for 迴圈，檢查 nums 裡的數字是否連續，若不連續則將缺少的範圍加入 ans 陣列中。    
        # range() 從0開始計至倒數前一個數，len() 則從1開始計。
        for c in range(len(nums)):
            # 1. 先檢查 nums[c] 是否為最後一個數字，若是則跳脫迴圈。
            # 上層 if 先被執行，剩下 elif 就會被跳過。
            if (c == (len(nums) - 1)):
                break   # 這裡的break會跳脫迴圈（這裡是For迴圈）
            # 2. 檢查 nums[c] 與 nums[c + 1] 是否存在不連續，若不連續則將缺少的範圍加入 ans 陣列中。
            elif ((nums[c] + 1) != (nums[c + 1])):
                a1 = nums[c] + 1
                a2 = nums[c + 1] - 1
                ans.append([a1, a2])    # Python List 裏可以存無限多個 List
    
        # 在 for 迴圈結束後，先檢查 nums[-1] 與 upper 是否相等，若不相等則將缺少的範圍加入 ans 陣列中。（相等則跳過）    
        if (upper != nums[-1]):
            ans.append([nums[-1] + 1, upper])

        # 最後回傳 ans。
        return ans

# ============================================================
# Attempt 3
# ============================================================
# 延續 Attempt 2 的程式碼，將其簡化成更精簡的版本。
# 發現自己其實不需要 a1 與 a2 這兩個變數。
# 發現不需要檢查 nums[c] 是否為最後一個數字，直接設定 for c in range(len(nums) - 1) 即可免除最後一個數字的檢查。

class Solution:
    def findMissingRanges(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        ans = []

        # Handle an empty list.
        if len(nums) == 0:
            return [[lower, upper]]

        # Check the missing range before the first element.
        if lower < nums[0]:
            ans.append([lower, nums[0] - 1])

        # Check missing ranges between adjacent elements.
        for c in range(len(nums) - 1):
            if nums[c + 1] - nums[c] > 1:
                ans.append([nums[c] + 1, nums[c + 1] - 1])

        # Check the missing range after the last element.
        if nums[-1] < upper:
            ans.append([nums[-1] + 1, upper])

        return ans