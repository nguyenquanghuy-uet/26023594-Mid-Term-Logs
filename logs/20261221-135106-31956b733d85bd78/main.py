A = int(input())
a, b = 1, 1
i = 1
if A == 0:
  print("Nhap so nguyen duong")
else:  
  while b <= A:
    a, b = b , a + b
    i+=1
  print(a, i)