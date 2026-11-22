class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        path = []

        def backtrack(index, remaining):

            if remaining == 0:
                result.append(path.copy())
                return

            if remaining < 0 or index == len(candidates):
                return

            path.append(candidates[index])
            backtrack(index, remaining - candidates[index])

            path.pop()

            
            backtrack(index + 1, remaining)

        backtrack(0, target)

        return result