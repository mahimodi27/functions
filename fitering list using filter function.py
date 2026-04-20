def is_long_name(names):
    return len(names)>5

lst= [ "Mahii", "Hriday", "Kinjal", "Nirav", "Neel", "Leo"]

filtered_list= filter(is_long_name, lst)

longnames= list(filtered_list)

print("the final list is:", longnames)

