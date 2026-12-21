class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
        dict_avail = {}

        res = []

        for el in nums1:
            dict_avail[el] = True

        for el in nums2:
            if el in dict_avail:
                if dict_avail[el] == True:
                    res.append(el)
                    dict_avail[el] = False

        return res