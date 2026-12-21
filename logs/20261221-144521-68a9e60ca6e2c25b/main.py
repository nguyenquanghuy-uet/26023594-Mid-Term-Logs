n = list(map(int,input().split()))
def sapxep(n):
  for i in n:
    while len(str(n[i])) != 1:
      n[i] //= 10
        if n[i] > n[i+1]:
          return n[i+1], n[i]
print(sapxep(n))
      
  
