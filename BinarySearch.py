def search(nums: list[int], n: int) -> int:
    l = 0
    u = len(nums) - 1

    while l <= u:
        mid = (l + u) // 2

        if nums[mid] == n:
            return mid
        elif nums[mid] < n:
            l = mid + 1
        else:
            u = mid - 1

    return -1


nums = [4, 7, 8, 12, 45, 99]
n = 45

pos = search(nums, n)
if pos != -1:
    print("Found at", pos + 1)
else:
    print("Not Found")