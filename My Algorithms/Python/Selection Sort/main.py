def selection_sort(values):
    n = len(values)
    for i in range(n - 1):
        least = i
        for j in range(i + 1, n):
            if values[j] < values[least]:
                least = j
        if least != i:
            values[i], values[least] = values[least], values[i]
    return values

def reversed_selection_sort(values):
    n = len(values)
    for i in range(n - 1):
        highest = i
        for j in range(i + 1, n):
            if values[j] > values[highest]:
                highest = j
        if highest != i:
            values[i], values[highest] = values[highest], values[i]
    return values

print(reversed_selection_sort([4, 3, 1, 0, -5, 4, 8, 9]))