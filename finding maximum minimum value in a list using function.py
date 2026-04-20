def max_min_value(numbers):
    max_value=numbers[0]
    min_value=numbers[0]

    for num in numbers:
        if num>max_value:
            max_value=num
        if num<min_value:
            min_value=num

    return max_value,min_value

user_input=input("enter numbers divided by soaces")
final_list=[int(x) for x in user_input.split()]
maximum, minimum= max_min_value(final_list)
print("the maximum value is:", maximum)
print("the minimum value is:", minimum)


