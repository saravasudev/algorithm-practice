def merge(left, right):
    result = []
    i = 0
    j = 0 

# left and right are two lists that are already sorted. result collects 
# the merged output. i points at the next unused item in left, and j does
# the same for right

    while i < len(left) and j < len(right):
        if left[i] <= right[j]: 
            result.append(left[i])
            i += 1 
        else: 
            result.append(right[j])
            j += 1

# while both lists still have items, compare the two front items and 
# take the smaller one. Only the pointer for the list you took from
# then moves forward. Using <= means that when two items are equal, the 
# one from the left goes first, which keeps requal items in their original
# order

    result.extend(left[i:])
    result.extend(right[j:])
    return result 

# The loop stops as soon as one list runs out. Whatever is left in the 
# other list is already sorted and bigger than everything in result, so it
# gets added to the end. One of these two lines always adds nothing 

# Test it before moving on 

print(merge([27, 38], [3, 43])) # [3, 27, 38, 43]

# Writing merge_sort 

def merge_sort(arr): 
    if len(arr) <= 1: 
        return arr 

# This is the base case. A list with 0 or 1 items is already sorted, and it's what stops
# the recursion 

    mid = len(arr) // 2 
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

# Find the middle with integer division, split the list, and sort each half by calling
# merge_sort on it. You don't need to trace every call. Trust that each call hands
# back a sorted half 

    return merge(left, right)

# Both halves are sorted now, so merging them gives the sorted whole 

print(merge_sort([38, 27, 43, 3, 9, 82, 10])) # [3, 9, 10, 27, 38, 43, 82]