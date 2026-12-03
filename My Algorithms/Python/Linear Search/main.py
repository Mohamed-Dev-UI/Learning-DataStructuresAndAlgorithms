def linear_search(values, target):
    n = len(values)
    for i in range(n):
        if values[i] == target:
            return True
    return False

print(linear_search([1, 3, 4, 5], 5))