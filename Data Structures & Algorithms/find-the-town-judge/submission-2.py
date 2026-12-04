class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        
        # do i need trusted by and trusts? probably better
        trusts_set = [0] * (n + 1)
        trusted_by_set = [0] * (n + 1)

        for trust_index, trusted_by_index in trust:
            trusts_set[trust_index] += 1
            trusted_by_set[trusted_by_index] += 1

        for index in range(1, n + 1):
            trust_score = trusts_set[index]
            trust_by_score = trusted_by_set[index]

            if trust_by_score == (n - 1) and trust_score == 0:
                return index


        return -1


