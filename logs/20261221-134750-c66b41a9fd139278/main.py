a = float(input())
b = float(input())
if a == 0 and b == 0:
  print("Vo so nghiem")
elif a == 0 and b != 0:
  print("Vo nghiem")
else:
  nghiem = -b / a
  print(f"{nghiem:.2f}")
