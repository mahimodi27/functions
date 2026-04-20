def remove_duplicates(original_list):
    unique_list=[]

    for item in original_list:
        if item not in unique_list:
            unique_list.append(item)

    return unique_list

user_input=input("enter numbers with spaces in between")
final_list= [int(x) for x in user_input.split()]
result= remove_duplicates(final_list)
print("the list with removed duplicate elements are:",result)
    
