n = int(input())

last_digit = n % 10 
is_same =True 
temp = n

while temp > 0:
    digit = temp % 10 
    if digit != last_digit:
        is_same = False 
        break 
    temp //=10 

if is_same :
    print("Yes")
else:
    print("No")