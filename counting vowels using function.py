def count_vowels(strings):
    vowels="aeiouAEIOU"

    v_count=0

    for char in strings:
        if char in vowels:
            v_count+=1
    return v_count

user_input= input("enter a string")

result= count_vowels(user_input)

print("the numbers of vowels are:", result)
