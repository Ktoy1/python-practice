""""
You get an array nums in which every value is 0, 1 or 2: 
three  colors, such as red, white and blue. 
Rearrange the array so that all the 0s come first, 
then all the 1s, then all the 2s, and return it. 
Solve it without a library sort function.
"""
nums = [2, 1, 0, 2, 0, 1, 1] # ---> [0, 0, 1, 1, 1, 2, 2]
def sortColors(nums):
    result = []
    zeros = []
    ones = []
    dobles = []
    for i in range(len(nums)):
        if nums[i] == 0:
            zeros.append(nums[i])
        elif nums[i] == 1:
            ones.append(nums[i])
        else:
            dobles.append(nums[i])
    result.extend(zeros)
    result.extend(ones)
    result.extend(dobles)   
    print(result)
sortColors(nums)

def sortColors(nums):
    zeros = ones = twos = 0
    for x in nums:
        if x == 0:
            zeros += 1
        elif x == 1:
            ones += 1
        else:
            twos += 1

    nums[:zeros] = [0] * zeros
    nums[zeros:zeros + ones] = [1] * ones
    nums[zeros + ones:] = [2] * twos
    return nums



