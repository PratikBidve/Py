def binary_search(nums:list[int], target:int) -> int:
    left:int=0
    right:int = len(nums) - 1

    while left <= right:
        mid: int = (left + right) // 2

        if nums[mid] == target:
            return mid

        elif nums[mid] < target:
            left = mid + 1

        else:
            right = mid - 1
    return -1

print(binary_search([-1, 0, 3, 5, 9, 12], 9))