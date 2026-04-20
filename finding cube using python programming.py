import random

original_list=[]
for i in range(10):
    original_list.append(random.randint(1,20))

cubed_list=[]
for num in original_list:
    cube=num**3
    cubed_list.append(cube)

print("the original list is:", original_list)
print("the cubed list is:", cubed_list)


