class Solution:
    def validWordSquare(self, words: list[str]) -> bool:
        for x in range(len(words)):
            for y in range(len(words[x])):
                if y >= len(words):
                    return False
                if x >= len(words[y]):
                    return False
                if (words[x][y] != words[y][x]):
                    return False
        return True
