class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        counts = Counter(hand)

        for start in sorted(hand):
            while counts[start] > 0:
                for card in range(start, start + groupSize):
                    if counts[card] == 0:
                        return False
                    
                    counts[card] -= 1

        return True