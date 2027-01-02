class Solution:
    def secondHighest(self, s: str) -> int:
        has_number = {int(char) for char in s if char.isdigit()}
        if len(has_number) < 2:
            return -1
        return sorted(has_number)[-2]

        