def bubble(arr):
    for i in range(1, len(arr)):
        while i > 0 and arr[i] < arr[i - 1]:
            arr[i], arr[i - 1] = arr[i - 1], arr[i]
            i -= 1
    return arr

a = [42, 69, 52, 72, 13, 37, 10]
sorted_a = bubble(a)
print(sorted_a)