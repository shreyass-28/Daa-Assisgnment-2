import random

def int_to_binary_check(n):
    binary = bin(n)[2:]  # convert to binary string
    pos = random.randint(0, len(binary)-1)
    bit = binary[-(pos+1)]  # from right (LSB = position 0)
    print(f"Number: {n} | Binary: {binary}")
    print(f"Random Position: {pos} | Bit: {bit}")
    print("True" if bit == '1' else "False")

# Example:
int_to_binary_check(25)