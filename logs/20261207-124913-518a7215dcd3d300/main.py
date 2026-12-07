def factorial(n: int) -> int:
  result=1
  if 0 <= n <= 20:
    for i in range(1, n+1):
      result *= i
  return result
n = int(input())
print(factorial(n))