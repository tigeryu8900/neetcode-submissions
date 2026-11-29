class Solution:
    ones = (
        "Zero",
        "One",
        "Two",
        "Three",
        "Four",
        "Five",
        "Six",
        "Seven",
        "Eight",
        "Nine",
        "Ten",
        "Eleven",
        "Twelve",
        "Thirteen",
        "Fourteen",
        "Fifteen",
        "Sixteen",
        "Seventeen",
        "Eighteen",
        "Nineteen",
    )
    tens = (
        "Zero",
        "Ten",
        "Twenty",
        "Thirty",
        "Forty",
        "Fifty",
        "Sixty",
        "Seventy",
        "Eighty",
        "Ninety",
    )

    def helper(self, num: int, words: list[str]) -> None:
        a, b, c = num // 100, num // 10 % 10, num % 10
        if num >= 100:
            words.append(Solution.ones[num // 100])
            words.append("Hundred")
            num %= 100
        if num >= 20:
            words.append(Solution.tens[num // 10])
            num %= 10
        if num:
            words.append(Solution.ones[num])

    def numberToWords(self, num: int) -> str:
        if not num:
            return "Zero"
        words = []
        if num >= 1_000_000_000:
            self.helper(num // 1_000_000_000, words)
            words.append("Billion")
            num %= 1_000_000_000
        if num >= 1_000_000:
            self.helper(num // 1_000_000, words)
            words.append("Million")
            num %= 1_000_000
        if num >= 1_000:
            self.helper(num // 1_000, words)
            words.append("Thousand")
            num %= 1_000
        if num:
            self.helper(num, words)
        return " ".join(words)
