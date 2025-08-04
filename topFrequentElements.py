class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        newDic = {}
        for num in nums:
            newDic[num] = 1 + newDic.get(num, 0)
        
        newList = []
        for num, counted in newDic.items():
            newList.append([counted, num])
        newList.sort()

        answerList = []
        while len(answerList) < k:
            answerList.append(newList.pop()[1])
        return answerList

def main():
    numbers = [1, 2, 2, 3, 3, 3]
    frequency = 2
    tmp = Solution()
    answer = tmp.topKFrequent(numbers, frequency)
    print(answer)


if __name__ == "__main__":
    main()