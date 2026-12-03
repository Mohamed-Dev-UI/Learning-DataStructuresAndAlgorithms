def insertion_sort(values):
    n = len(values)
    for i in range(1, n):
        value = values[i]
        pos = i
        while pos > 0 and value < values[pos - 1]:
            values[pos] = values[pos - 1]
            pos -= 1
        values[pos] = value
    return values

def reversed_insertion_sort(values):
    n = len(values)
    for i in range(1, n):
        value = values[i]
        pos = i
        while pos > 0 and value > values[pos - 1]:
            values[pos] = values[pos - 1]
            pos -= 1
        values[pos] = value
    return values

print(insertion_sort([4, 2, -5, 3, 0, 8, 9]))