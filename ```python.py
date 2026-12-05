def sum(n):
    if n == 0:        # Base case
        return 0
    else:
        return n + sum(n - 1)  # Recursive case

print(sum(10))