class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []

        def backtrack(start, path, total):
            if total == target:
                result.append(path[:])
                return

            if total > target:
                return

            for i in range(start, len(candidates)):
                path.append(candidates[i])

                # i is passed again because the same number
                # can be chosen multiple times
                backtrack(i, path, total + candidates[i])

                path.pop()

        backtrack(0, [], 0)
        return result
