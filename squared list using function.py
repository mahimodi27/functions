def calculate_squares(numbers):
    squared_list=[]

    for num in numbers:
        squared_list.append(num**2)

    return squared_list


user_input=input("enter the numbers with space in between")

final_list=[int(x) for x in user_input.split()]

result= calculate_squares(final_list)

print("the squared list is:",result)
