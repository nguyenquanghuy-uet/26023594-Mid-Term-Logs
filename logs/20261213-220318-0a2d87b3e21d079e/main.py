n = input().strip()
so = [int(x) for x in n.split()] if n else[]
if so :
  tanso = {}
  for x in so:
    if x in tanso:
      tanso[x] += 1
    else :
      tanso[x] = 1
  max_dem = 0
  for dem in tanso.values():
    if dem > max_dem:
      max_dem = dem
  k = None
  for so, dem in tanso.items():
    if dem == max_dem:
      if k is None or so < k:
        k = so
  print(k)