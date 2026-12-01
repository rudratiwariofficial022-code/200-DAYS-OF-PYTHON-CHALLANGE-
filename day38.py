
n = int(input())

last_digit = n  %  10 
temp = n 
has_zero =  False

while temp > 0 :
    digit = temp % 10 
    if digit == 0:
        has_zero = True
        break 
    temp = temp // 10 
if has_zero:
    print("Yes")
else:
    print("NO")