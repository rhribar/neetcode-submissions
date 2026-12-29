class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        
        fives = 0
        tens = 0
        twenties = 0

        for bill in bills:
            if bill == 5:
                fives += 1
            elif bill == 10:
                tens += 1

                if not fives >= 1:
                    return False
                else:
                    fives -= 1

            elif bill == 20:
                twenties += 20

                if tens >= 1 and fives >= 1:
                    tens -= 1
                    fives -= 1
                elif fives >= 3:
                    fives -= 3
                else:
                    return False

        return True
                    