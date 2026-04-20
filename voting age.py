def voting_age(age):
    if age>=18:
        print("eligible to vote")

    else:
        print("not eligible to vote")
    


    try:
        user_input=int(input("enter your age"))

        if user_input<0:
            print("age is not eligible")

        else:
            voting_age(user_input)

    except ValueError:
        print("invalid output")
        
        
