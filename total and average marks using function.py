def calculate_marks(marks):
    total= sum(marks)
    average= total/ len(marks)

    return total, average

user_input=[float(input("enter marks for {i+1}")) for i in range(5)]

total_marks, average_marks = calculate_marks(user_input)

print("the total marks are:", total_marks)
print("the average_marks are:", average_marks)
