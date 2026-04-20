def merged_lists(list1,list2):
    combined_list= list1+list2
    return combined_list

input1= input("enter numbers with space in between")
final1= [int(x) for x in input1.split()]

input2= input("enter numbers with space in between")
final2= [int(x) for x in input2.split()]

combined= merged_lists(final1, final2)

print("the first list is:", final1)
print("the second list is:", final2)
print("the combined list is:", combined)

