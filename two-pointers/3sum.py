"""
You get a list of integers nums. Find every triplet 
[a, b, c] of values taken from three different positions 
of nums with a + b + c = 0. Write each triplet in non-decreasing 
order (a ≤ b ≤ c) and list each distinct triplet once, 
even when several choices of positions produce it. Return 
the triplets sorted by their first value, then by their second.
"""

nums = [-2, 0, 1, 1, -1, 2] # ---> [[-2, 0, 2], [-2, 1, 1], [-1, 0, 1]]

def three_sum(nums):
    nums.sort()
    n = len(nums)
    res = []

    for i in range(n - 2):
        # пропускаем дубликаты для первого элемента
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        # если первый уже положительный — дальше сумма не будет нулевой
        if nums[i] > 0:
            break

        l, r = i + 1, n - 1
        while l < r:
            s = nums[i] + nums[l] + nums[r]
            if s < 0:
                l += 1
            elif s > 0:
                r -= 1
            else:
                res.append([nums[i], nums[l], nums[r]])
                l += 1
                r -= 1
                # пропускаем дубликаты
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
                while l < r and nums[r] == nums[r + 1]:
                    r -= 1

    return res
print(three_sum(nums))