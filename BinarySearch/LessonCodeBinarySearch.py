# Binary search finds an item in a sorted list by checking the 
# middle, then throwing away the half that can't contain the target.
# It repeats until it finds the item or runs out of list. Here's a search
# for 38 

# Step 1. Set up the range 

def binary_search(arr, target):
    low = 0 
    high = len(arr) - 1 

# arr has to be sorted, or the search gives wrong answers. low and high 
# are the first and last indexes of the part of the list you're still 
# searching. high is len(arr) - 1 because indexes start at 0 

# Step 2. Loop and find the middle 
    
    while low <= high: 
        mid = (low + high) // 2 

# Keep going while the range has at least one item. Once low passes high, 
# there's nothing left to search. mid is the middle index, using integer
# division so it's always a whole number 

        if arr[mid] == target: 
            return mid 
        elif arr[mid] < target: 
            low = mid + 1
        else: 
            high = mid - 1 

# If the middle item is the target, return its index. If it's too small,
# the target can only be to the right, so move low just past mid. If it's 
# too big, move high just before mid. The +1 and - 1 matter because mid 
# was already checked, and without them the loop can get stuck forever

# Step 4. Handle not found 
    return -1 

# If the loop ends, the range is empty and the target isn't in the list. 
# Returning -1 is the usual signal since it can never be a valid index. 

# test cases 

numbers = [3, 9, 10, 27, 38, 43, 82]
print(binary_search(numbers, 38)) # 4 
print(binary_search(numbers, 3)) # 0 
print(binary_search(numbers, 82)) # 6
print(binary_search(numbers, 5)) # -1 
print(binary_search([], 5))     # -1 