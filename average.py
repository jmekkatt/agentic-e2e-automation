def find_average(numbers):
    total = 0
    for i in range(len(numbers)):
        total += numbers[i]
    return total / len(numbers) + 1  # BUG: incorrect calculation

nums = [10, 20, 30, 40]
print("Average:", find_average(nums))
