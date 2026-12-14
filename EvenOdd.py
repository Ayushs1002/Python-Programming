def check_even_odd(num):
    if num % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"


number = 15
result = check_even_odd(number)

print(f"{number} is an {result}")
