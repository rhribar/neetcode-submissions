class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_position = {}

        for index, character in enumerate(s):
            last_position[character] = index

        result = []
        partition_start = 0
        partition_end = 0

        for index, character in enumerate(s):
            # This partition must contain the final occurrence
            # of every character encountered inside it.
            partition_end = max(
                partition_end,
                last_position[character],
            )

            # Every encountered character now ends within this partition.
            if index == partition_end:
                partition_length = partition_end - partition_start + 1
                result.append(partition_length)

                partition_start = index + 1

        return result