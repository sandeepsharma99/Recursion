def merge_sort(arr,low, high):
    if (low>=high):
        return 

    mid = (low+high)//2

    merge_sort(arr,low,mid)
    merge_sort(arr,mid+1,high)
    merge(arr, low, mid, high)

def merge(arr, low, mid, high):
    temp = []

    left = low
    right = mid+1
    # Merge the two sorted halves
    while left<=mid and right <= high:
        if arr[left] <= arr[right]:
            temp.append(arr[left])
            left+=1
        else :
            temp.append(arr[right])
            right +=1
    # Copy remaining elements from left half
    while left <= mid :
        temp.append(arr[left])
        left+=1
    # Copy remaining elements from right half
    while right <= high :
        temp.append(arr[right])
        right+=1
    # Copy back to the original array
    for i in range(low,high+1):
        arr[i] = temp[i-low]

arr = [4,2,5,3,1,2,8,5,6,2,1,5]

merge_sort(arr,0,len(arr)-1)
print(arr)


# Time: O(n log n)
#Space: O(n) (temporary array used during merging)