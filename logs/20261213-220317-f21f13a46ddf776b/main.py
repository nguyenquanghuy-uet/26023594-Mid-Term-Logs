n = input().strip()
t = tuple(n.split()) if n else ()
if t:
  dau = t[0]
  cuoi = t[-1]
  daonguoc = t[::-1]
  print(dau, cuoi, daonguoc)
  
  
