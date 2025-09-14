def linear_search(arr, key):
    steps = 0   # counter for iterations
    for i in range(len(arr)):
        steps += 1
        if arr[i] == key:
            print(f"Steps taken: {steps}")
            return i
    print(f"Steps taken: {steps}")
    return -1

# Example usage
numbers = [10, 20, 30, 40, 50]
target = 30

result = linear_search(numbers, target)
if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")