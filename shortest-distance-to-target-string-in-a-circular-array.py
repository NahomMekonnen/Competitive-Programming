class Solution:
    def closestTarget(self, words: list[str], target: str, startIndex: int) -> int:
        f, b = 0, 0 
        i, n = startIndex, len(words)
        while words[i] != target :
            i = (i + 1) % n
            f += 1
            if i == startIndex :
                f = -1
                break

        i = startIndex
        while words[i] != target :
            i = (i - 1) % n
            b += 1
            if i == startIndex :
                b = -1
                break
        
        return min(f, b)