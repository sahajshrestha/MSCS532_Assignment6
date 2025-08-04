def deterministic_select(arr, k):
    def partition(arr, pivot):
        low = [x for x in arr if x < pivot]
        high = [x for x in arr if x > pivot]
        equal = [x for x in arr if x == pivot]
        return low, equal, high

    def select(arr, k):
        if len(arr) <= 5:
            return sorted(arr)[k]
        sublists = [arr[i:i+5] for i in range(0, len(arr), 5)]
        medians = [sorted(sublist)[len(sublist)//2] for sublist in sublists]
        median_of_medians = select(medians, len(medians)//2)
        low, equal, high = partition(arr, median_of_medians)
        if k < len(low):
            return select(low, k)
        elif k < len(low) + len(equal):
            return median_of_medians
        else:
            return select(high, k - len(low) - len(equal))
    
    if k < 0 or k >= len(arr):
        raise IndexError("Index out of bounds")
    return select(arr, k)
