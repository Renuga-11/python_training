#replace every element in the array with the sum of its every other element
n = int(input())
arr = list(map(int, input().split()))
total_sum = sum(arr)
result = [total_sum - x for x in arr]
print(*result)
