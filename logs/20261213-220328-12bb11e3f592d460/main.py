def tongcucdaidiaphuong(n):
  tong = 0
  for i in range(1, len(n)-1):
    if n[i] > n[i+1] and n [i]> n[i-1]:
      tong += n[i]
  return tong
a = list(map(int, input().split()))
print(tongcucdaidiaphuong(a))
