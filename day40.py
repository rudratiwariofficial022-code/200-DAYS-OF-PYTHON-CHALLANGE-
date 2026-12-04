# Read base (a) and exponent (b)
a = int(input())
b = int(input())

# Calculate a raised to the power b using multiplication in a loop
result = 1
for _ in range(b):
    result *= a

print(result)


