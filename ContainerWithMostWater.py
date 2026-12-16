class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        left = 0
        right = n - 1
        max_area = 0
        while left < right:
            width = right - left
            used_height = min(height[left],height[right])
            area = width * used_height
            max_area = max(max_area, area)
            if(height[left] < height[right]):
                left += 1
            else:
                right -= 1
        return max_area

if __name__ == "__main__":
    height = input("Enter the heights of the lines separated by spaces: ").strip().split()
    height = [int(h) for h in height]
    solution = Solution()
    print(solution.maxArea(height))