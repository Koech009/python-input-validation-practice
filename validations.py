def validate_name(name):
    if not name:
        raise ValueError("Name cannot be empty.")
    if not name.replace(" ", "").isalpha():
        raise ValueError("Name can only contain letters and spaces.")


def validate_age(age):
    if not age.isdigit():
        raise ValueError("Age must be a positive integer.")

    age = int(age)

    if age <= 0:
        raise ValueError("Age must be greater than zero.")


def validate_email(email):
    if not email:
        raise ValueError("Email cannot be empty.")
    if "@" not in email:
        raise ValueError("Invalid email format.")


def get_valid_input(prompt, validation_function):
    while True:
        value = input(prompt)

        try:
            validation_function(value)
            return value
        except ValueError as e:
            print("Error:", e)
            print("Please try again.\n")


# MAIN PROGRAM
name = get_valid_input("Enter your name: ", validate_name)
age = get_valid_input("Enter your age: ", validate_age)
email = get_valid_input("Enter your email: ", validate_email)

print("\nRegistration successful!")
print("Name:", name)
print("Age:", age)
print("Email:", email)
