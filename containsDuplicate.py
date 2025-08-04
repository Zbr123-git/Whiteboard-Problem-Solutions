class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            for r in range(i +1, len(nums)):
                if nums[i] == nums[r]:
                    return True
        return False
        
def main():
    tmp = Solution()
    print(tmp.hasDuplicate([1, 2, 3, 4]))

if __name__ == "__main__":
    main()