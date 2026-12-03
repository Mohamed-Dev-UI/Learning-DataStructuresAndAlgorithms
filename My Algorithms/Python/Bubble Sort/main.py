def bubble_sort(values):
    n = len(values)
    for iteration in range(n):
        for index in range (n - 1):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
    return values

def reversed_bubble_sort(values):
    n = len(values)
    for iteration in range(n):
        for index in range(n - 1):
            if values[index] < values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
    return values

print(bubble_sort([2, 4, 8, 1, 0, 3, 7, 5]))