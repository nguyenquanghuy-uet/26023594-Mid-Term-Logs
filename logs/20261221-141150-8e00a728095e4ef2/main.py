def bubble_sort(arr):
  for i in range(len(arr)):
    for j in range(i):
      if a[j] > a[j+1]:
        a[j], a[j+1] = a[j+1], a[j]
  return a[j], a[j+1]
arr = list(map(int,input().split()))
print(bubble_sort(arr))