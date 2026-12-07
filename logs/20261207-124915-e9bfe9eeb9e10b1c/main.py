def is_perfect_number(x:int) -> bool:
    if x <= 1:
      return False
    i = 1
    n1 = 0
    while i < x:
        if x % i == 0:
            n1 += i
        i += 1
    if n1 == x:
        return True
    return False
x = int(input())
print(is_perfect_number(x))
