def get_valid_age():
    while True:
        try:
            age=int(input("enter your age:"))
            if age  >=0 or age <=80:
                print(f"your entered age is valid:{age}")
                break
            else:
                print("error:Age must be between 0 and 80. please enter a valid age.")
        except ValueError:
            print("error:invalid input. please enter a numerical value for age.")
get_valid_age()