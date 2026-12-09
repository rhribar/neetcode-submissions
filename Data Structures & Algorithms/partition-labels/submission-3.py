class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_position = {}

        for index, char in enumerate(s):
            last_position[char] = index

        result = []
        partition_start = 0
        partition_end = 0

        for index, char in enumerate(s):
            partition_end = max(partition_end, last_position[char])

            if index == partition_end:
                partition_length = partition_end - partition_start + 1
                result.append(partition_length)

                partition_start = index + 1

        return result