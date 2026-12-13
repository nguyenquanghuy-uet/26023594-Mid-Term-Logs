n = input().strip()
if not n:
  k = []
else:
  so = [int(x) for x in n.split()]
  tong = 0
  k = []
  for x in so:
    tong += x
    k.append(tong)
print(k)
