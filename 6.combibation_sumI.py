# The same number may be chosen from candidates unlimited number of times.

def combination_sum(combination, target):
    curr = []
    res = []

    def backtracking(idx, total):
        if total == target:
            res.append(curr[:])
            return

        if total > target or idx == len(combination):
            return

        # Take
        curr.append(combination[idx])
        backtracking(idx, total + combination[idx])

        # Backtrack
        curr.pop()

        # Don't take
        backtracking(idx + 1, total)

    backtracking(0, 0)
    return res


combination = [1, 2, 3]
target = 3

print(combination_sum(combination, target))

# TypeError: 'str' object does not support item assignment