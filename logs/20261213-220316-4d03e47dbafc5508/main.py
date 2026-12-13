n = input().strip()
so = [int(x) for x in n.split()] if n else[]
dem = {'positives':0,'negatives':0, 'zeros':0}
for x in so:
  if x > 0:
    dem['positives']+= 1
  elif x < 0:
    dem['negatives']+= 1
  elif x == 0:
    dem['zeros']+= 1
print(dem)