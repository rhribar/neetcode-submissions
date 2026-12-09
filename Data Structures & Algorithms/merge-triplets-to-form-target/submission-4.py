class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        merged = [0, 0, 0]

        for triplet in triplets:
            # This triplet would permanently exceed the target.
            if (
                triplet[0] > target[0]
                or triplet[1] > target[1]
                or triplet[2] > target[2]
            ):
                continue

            # This triplet is safe to merge.
            for index in range(3):
                merged[index] = max(
                    merged[index],
                    triplet[index],
                )

        return merged == target