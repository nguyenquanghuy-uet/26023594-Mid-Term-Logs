import sys


def binary_search(arr, left, right, target):
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def _solve_stdin():
    data = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
    if len(data) < 2:
        return

    arr = list(map(int, data[0].split()))
    target = int(data[-1].split()[0])
    print(binary_search(arr, 0, len(arr) - 1, target))


if __name__ == "__main__":
    _solve_stdin()