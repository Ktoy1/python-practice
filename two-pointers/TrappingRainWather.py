"""
A row of bars stands side by side, each 
one unit wide: height[i] is the height of bar i. 
Rain collects in the dips between bars. 
Water stays above a bar only if a taller bar stands
somewhere to its left and somewhere to its right; 
past the first and the last bar it runs off. 
Return the total units of water the row holds
"""

height = [0, 3, 1, 0, 2, 5, 1, 2] # ---> 7

def trap(height):
    left, right = 0, len(height) - 1  
    left_max = right_max = 0
    water = 0

    while left < right:
        if height[left] < height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1

    return water
v = trap(height)
print(v)