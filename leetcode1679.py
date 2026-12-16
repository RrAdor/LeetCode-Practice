from rpds import List

def maxOperations(nums: List[int], k: int) -> int:
        nums = sorted(nums)
        l, r = 0, len(nums) - 1
        ans = 0
        while l<r:
            if nums[l] + nums[r] == k:
                ans += 1
                l += 1
                r -= 1
            elif nums[l] + nums[r] < k:
                l += 1
            else:
                r -= 1
        return ans

if __name__ == "__main__":
    nums = input("Enter the numbers separated by spaces: ").strip().split()
    nums = [int(num) for num in nums]
    k = int(input("Enter the target sum k: "))
    print(maxOperations(nums, k))