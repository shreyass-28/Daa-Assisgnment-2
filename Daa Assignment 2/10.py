def karatsuba(x, y):
    if x < 10 or y < 10:
        return x * y

    n = max(len(str(x)), len(str(y)))
    half = n // 2

    x_high, x_low = divmod(x, 10**half)
    y_high, y_low = divmod(y, 10**half)

    a = karatsuba(x_high, y_high)
    d = karatsuba(x_low, y_low)
    e = karatsuba(x_high + x_low, y_high + y_low) - a - d

    return a * 10**(2*half) + e * 10**half + d

# Example:
num1 = 12345678
num2 = 87654321
print(f"{num1} × {num2} = {karatsuba(num1, num2)}")