def count_odd_even(numbers):
    evencount=0
    oddcount=0

    for num in numbers:
        if num%2==0:
            evencount+=1
        else:
            oddcount+=1

    return evencount,oddcount

user_input=input("enter numbers divided by spaces")
final_list=[int(x) for x in user_input.split()]
even_count, odd_count= count_odd_even(final_list)

print("the final even count is:",even_count)
print("the final odd count is:",odd_count)

