from functools import reduce

def max_number(a,b):
    if a>b:
        return a
    else:
        return b

user_input=input("enter numbers with spaces in between")
final_list=[int(x) for x in user_input.split()]

if final_list:
    max_num=reduce(max_number,final_list)

print("the maximum number is:", max_num)
