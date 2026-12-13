n = input().strip()
if not n:
  k = []
else: 
  so = [int(x) for x in n.split()]
  k = list(dict.fromkeys(so))
print(k)