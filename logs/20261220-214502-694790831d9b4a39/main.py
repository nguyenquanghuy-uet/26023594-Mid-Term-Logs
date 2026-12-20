def dem(arr: list, x: int) -> int:
    dem = 0
    for item in arr:
        if item == x:
            dem += 1
    return dem
arr = list(map(int, input().split()))
x = int(input())
print(dem(arr,x))