n = input().split()
dem = {}
for x in n:
  dem[x] = dem.get(x,0) + 1
print(dem)