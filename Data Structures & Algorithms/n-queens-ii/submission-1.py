class Solution:
    def helper(self, n: int, hmask: int, pmask: int, mmask: int, i: int) -> int:
        return (
            1
            if i == n
            else sum(
                self.helper(n, hmask | h, pmask | p, mmask | m, i + 1)
                for j in range(n)
                if (
                    not (h := 1 << j) & hmask
                    and not (p := 1 << (i + j)) & pmask
                    and not (m := 1 << (i + n - j)) & mmask
                )
            )
        )

    def totalNQueens(self, n: int) -> int:
        return self.helper(n, 0, 0, 0, 0)
