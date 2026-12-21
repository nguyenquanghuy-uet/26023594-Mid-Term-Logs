n = list(map(int,input().split()))
i = 0
while len(str(n[i])) != 1:
  n[i] //= 10
  i += 1
print(n[i])