class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_position = {}

        for index, char in enumerate(s):
            last_position[char] = index

        res = []
        part_start = 0
        part_end = 0

        for index, char in enumerate(s):
            part_end = max(part_end, last_position[char])

            if index == part_end:
                part_length = part_end - part_start + 1

                res.append(part_length)

                part_start = index + 1

        return res
            
            
        