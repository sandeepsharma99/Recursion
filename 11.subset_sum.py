result = []
def subset_sum(ind, curr_sum, arr, result):
    # Base case
    if ind == len(arr):
        result.append(curr_sum)
        return

    # Pick the current element
    subset_sum(ind + 1, curr_sum + arr[ind], arr, result)

    # Don't pick the current element
    subset_sum(ind + 1, curr_sum, arr, result)


# Input
arr = [3, 1, 2]

subset_sum(0, 0, arr, result)

result.sort()
print(result)