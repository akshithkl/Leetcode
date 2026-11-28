from collections import Counter
class Solution:
    def isNStraightHand(self, hand, groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)

        for card in sorted(count):
            if count[card] > 0:
                freq = count[card]

                for x in range(card, card + groupSize):
                    if count[x] < freq:
                        return False

                    count[x] -= freq

        return True

hand = [1,2,3,6,2,3,4,7,8]
groupSize = 3

print(Solution().isNStraightHand(hand, groupSize))