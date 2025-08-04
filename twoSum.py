#Zach Brower    8/3/2025
#Lab 11
#Creating functions to find target combinations of numbers for pairs using different methods

def twoSumDictAll(nums, target):
    newDict = {}
    newList = []

    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in newDict:
            newList.append([newDict[complement], i])
        newDict[nums[i]] = i  
    return newList


def twoSumLoopsAll(nums, target):
    newList = []
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] + nums[j] == target:
                newList.append([i, j])
    return newList
                    



def twoSumDict(nums, target):
        #CITATION: URL - https://interviewing.io/questions/two-sum
        #CITATION: AURTHOR - Wagner, Tom / Platt, Dominic
        #CITATION: DATE WRITTEN -
        #CITATION: DATE ACCESSED - 8/3/2025

        # Our hash table that stores at which index the number is at
        numToIndex = {}
        
        # 1. Iterate over every number in the array
        for i in range(len(nums)):
            # 2. Calculate the complement that would sum to our target
            complement = target - nums[i]
            
            # 3. Check if that complement is in our hash table
            if complement in numToIndex:
                return numToIndex[complement], i
            
            # 4. Add the current number to our hash table
            numToIndex[nums[i]] = i




def twoSumLoops(nums, target):
        #CITATION: URL - https://interviewing.io/questions/two-sum
        #CITATION: AURTHOR - Wagner, Tom / Platt, Dominic
        #CITATION: DATE WRITTEN -
        #CITATION: DATE ACCESSED - 8/3/2025

        # 1. Iterate over every possible number pair
        for i in range(len(nums)):
            # j is always ahead of i so that we don't re-evaluate already evaluated sums
            for j in range(i+1, len(nums)):
                # 2. Check if a given pair adds up to our target
                if nums[i] + nums[j] == target:
                    # Return the indices when a pair has been found
                    return i, j


def main():
    nums = [5, 2, 3, 6]
    target = 8
    answer = twoSumLoops(nums, target), twoSumDict(nums, target), twoSumLoopsAll(nums, target), twoSumDictAll(nums, target)
    print(answer)







if __name__ == "__main__":
    main()