dsach1 = list(map(int, input().split()))
dsach2 = list(map(int, input().split()))
chung = []
daco = list()
for x in dsach1:
  if x in dsach2 and x not in daco:
    daco.append(x)
    chung.append(x)
print(chung)
print(daco)