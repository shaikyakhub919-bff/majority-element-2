def majority_element(arr):
    count = 0
    candidate = None

    for num in arr:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1

    if arr.count(candidate) > len(arr) // 3:
        return candidate
    else:
        return "No majority element"


# Direct example
arr = [2, 2, 1,3,3,3, 2,3]

print("Array:", arr)
print("Majority Element:", majority_element(arr))
