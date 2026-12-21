#def is_isomorphic(a: str, b: str) -> bool:
#    # Add your code here
#  if len(a) != len(b):
#   return False
#  n = len(a)  
#  for i in range(n):
 #   for j in range(n):
 #     if (a[i]==a[j] != (b[i])==b[j]):
 #       return False
 # return True
#a, b = input().split()
#print(is_isomorphic(a, b))
def is_isomorphic(a:str, b:str) -> bool:
  return len(a) == len(b) == len(zip(a,b))
a, b = input().split()
print(is_isomorphic(a,b))