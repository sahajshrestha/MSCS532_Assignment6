import random

def randomized_select(arr, k):
    def quickselect(arr, k):
        if len(arr) == 1:
            return arr[0]
        pivot = random.choice(arr)
        lows = [el for el in arr if el < pivot]
        highs = [el for el in arr if el > pivot]
        pivots = [el for el in arr if el == pivot]
        
        if k < len(lows):
            return quickselect(lows, k)
        elif k < len(lows) + len(pivots):
            return pivot
        else:
            return quickselect(highs, k - len(lows) - len(pivots))

    if k < 0 or k >= len(arr):
        raise IndexError("Index out of bounds")
    return quickselect(arr, k)
