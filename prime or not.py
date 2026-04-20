import math

def check_prime_or_not(number):
    if number<= 1:
        return False

    for i in range(2, int(math.sqrt(number)+1)):
        if number%i==0:
            return False
    return True

user_input=int(input("enter a number"))

result=check_prime_or_not(user_input)

print("the result is:",result)
