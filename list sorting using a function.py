def sort_my_list(numbers):
    sorted_list= sorted(numbers)
    return sorted_list

user_input= input("enter numbers with spaces in between")
final_list= [int(x) for x in user_input.split()]

result= sort_my_list(final_list)
print("the sorted list is:", result)
