line = input().strip()
k = int(input().strip())
if not line:
  result = []
else: 
  t = tuple(int(x) for x in line.split())
n = len(t)
if n == 0:
  xoay = ()
else: 
  s = k%n
  xoay = t[s:] + t[:s]
print(xoay)