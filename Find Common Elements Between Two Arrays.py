class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        answer1, answer2 = 0, 0
        n1, n2 = defaultdict(int), defaultdict(int)
        for i in nums1 :
            n1[i] += 1
        for i in nums2 :
            n2[i] += 1
        
        for i in n1 :
            if n2[i] > 0 :
                answer1 += n1[i]
        for i in n2 :
            if n1[i] > 0 :
                answer2 += n2[i]
        
        return [answer1, answer2]