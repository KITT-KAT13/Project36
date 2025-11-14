age_input = input("Enter your age: ")

# Check if the input is a number
if age_input.isdigit():
    age = int(age_input)

    if 10 <= age <= 20:
        print("Your age is between 10 and 20.")
    else:
        print("Your age is not between 10 and 20.")
else:
    print("Invalid input. Please enter a number.")
