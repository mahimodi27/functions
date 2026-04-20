def find_sum(num_list):
    total=0

    for num in num_list:
        total+=num

    return total


try:

    user_input=input("enter integers separeted by spaces")
    final_list= [int(x) for x in user_input.split()]
    result= find_sum(final_list)
    print("the sum of all the numbers in the list is:",result)

except ValueError:
    print("invalid input. Please enter a numeric digit")
    
