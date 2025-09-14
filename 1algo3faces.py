def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i   # return index
    return -1

# Example usage
numbers = [10, 20, 30, 40, 50]
target = 30

result = linear_search(numbers, target)
if result != -1:
    print(f"Element found at index {result}")
else:
    print("Element not found")