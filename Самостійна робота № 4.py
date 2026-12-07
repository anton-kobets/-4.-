number = 13

mask = 1 << 3
bit_is_set = (number & mask) != 0
result = number << 3

print(f"3-й біт увімкнений: {bit_is_set}, Число * 8: {result}")

