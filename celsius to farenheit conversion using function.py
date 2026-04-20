def c_to_f(number):
    farenheit= (number * (9/5))+32
    return farenheit

user_input=float(input("enter a number"))

result= c_to_f(user_input)

print("the final temp in farenheit is:", result)
