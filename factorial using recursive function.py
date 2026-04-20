def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n* factorial(n-1)

try:
    num=int(input("enter a non-negative interger:"))

    if num<0:
        print("Factorial is not defined for negative numbers")

    else:
        result=factorial(num)
        print(result)

except ValueError:
    print("enter a numeric value")
    
