class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        
        res = []
        first_index = 0
        second_index = 0

        while first_index < len(firstList) and second_index < len(secondList):
            first_start, first_end = firstList[first_index]
            second_start, second_end = secondList[second_index]

            overlap_start = max(first_start, second_start)
            overlap_end = min(first_end, second_end)

            if overlap_start <= overlap_end:
                res.append([overlap_start, overlap_end])

            if first_end < second_end:
                first_index += 1
            else:
                second_index += 1

        return res





        """
        
        result = []
        first_index = 0
        second_index = 0

        while (
            first_index < len(firstList)
            and second_index < len(secondList)
        ):
            first_start, first_end = firstList[first_index]
            second_start, second_end = secondList[second_index]

            # Calculate the overlap.
            overlap_start = max(first_start, second_start)
            overlap_end = min(first_end, second_end)

            if overlap_start <= overlap_end:
                result.append([overlap_start, overlap_end])

            # Discard the interval that ends first.
            if first_end < second_end:
                first_index += 1
            else:
                second_index += 1

        return result"""