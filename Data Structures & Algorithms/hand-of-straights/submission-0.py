class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # Every group must contain exactly groupSize cards.
        if len(hand) % groupSize != 0:
            return False

        # Number of copies remaining for each card.
        counts = Counter(hand)

        # Process cards from smallest to largest.
        for start in sorted(counts):
            # There may be multiple copies of `start`,
            # so multiple groups may need to begin here.
            while counts[start] > 0:

                # Try to construct:
                # start, start + 1, ..., start + groupSize - 1
                for card in range(start, start + groupSize):
                    # A required consecutive card is unavailable.
                    if counts[card] == 0:
                        return False

                    # Use one copy of this card.
                    counts[card] -= 1

        # Every card was successfully placed into a group.
        return True