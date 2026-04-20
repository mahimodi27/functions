def calculate_power(base,exponent):
    final=base**exponent
    return final

user_base=float(input("enter the basde number"))
user_exponent= float(input("enter the exponent number"))
final_result= calculate_power(user_base,user_exponent)
print("the answer is:",final_result)
