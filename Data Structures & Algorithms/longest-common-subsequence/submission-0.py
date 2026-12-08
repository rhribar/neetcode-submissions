class Solution:
    def longestCommonSubsequence(
        self,
        text1: str,
        text2: str,
    ) -> int:
        rows = len(text1) + 1
        columns = len(text2) + 1

        common_length = [
            [0] * columns
            for _ in range(rows)
        ]

        for prefix1_length in range(1, rows):
            for prefix2_length in range(1, columns):
                char1 = text1[prefix1_length - 1]
                char2 = text2[prefix2_length - 1]

                if char1 == char2:
                    common_length[prefix1_length][prefix2_length] = (
                        1
                        + common_length[
                            prefix1_length - 1
                        ][
                            prefix2_length - 1
                        ]
                    )
                else:
                    without_char1 = common_length[
                        prefix1_length - 1
                    ][
                        prefix2_length
                    ]

                    without_char2 = common_length[
                        prefix1_length
                    ][
                        prefix2_length - 1
                    ]

                    common_length[prefix1_length][prefix2_length] = max(
                        without_char1,
                        without_char2,
                    )

        return common_length[-1][-1]