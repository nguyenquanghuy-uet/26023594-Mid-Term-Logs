n = list(map(int,input().split()))
while len(n[i]) != 1:
  n[i] //= 10
  i += 1
print(n[i])