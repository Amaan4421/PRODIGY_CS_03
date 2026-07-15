# 14-07-2026
# Amaan Sajina
# Prodigy_CS_03 Password Strength Check Program

# 14-07-2026
# Amaan Sajina
# Prodigy_CS_03
# Password Strength Checker

import string

#function to check password strength
def check_password_strength(password):

    ratePassword = 0
    feedbackOnPassword = []

    #check password length...shoule be 8 characters or more
    if len(password) >= 8:

        #increase rating if condition is true
        ratePassword += 1
    else:
        feedbackOnPassword.append("Password should be at least 8 characters long!!!")


    #check uppercase letters...should be one uppercase letter
    if any(char.isupper() for char in password):

        #increase rating if condition is true
        ratePassword += 1
    else:
        feedbackOnPassword.append("Add at least one uppercase letter!!!")


    #check lowercase letters...should be one lowercase letter
    if any(char.islower() for char in password):

        #increase rating if condition is true
        ratePassword += 1
    else:
        feedbackOnPassword.append("Add at least one lowercase letter!!!")


    #check numbers
    if any(char.isdigit() for char in password):

        #increase rating if condition is true
        ratePassword += 1
    else:
        feedbackOnPassword.append("Add at least one number!!!")


    #check special characters
    if any(char in string.punctuation for char in password):

        #increase rating if condition is true
        ratePassword += 1
    else:
        feedbackOnPassword.append("Add at least one special character such as @,!,$,#!!!")


    #rate the password and give the result to user based on password entered
    if ratePassword <= 2:
        strength = "Weak"
    elif ratePassword == 3:
        strength = "Medium"
    elif ratePassword == 4:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, ratePassword, feedbackOnPassword


# Main program
def main():

    print("===================================")
    print("     Password Strength Checker")
    print("===================================")

    while True:

        print("================================")
        print("Note: Make sure you add at least one uppercase letter, one lowercase letter and should be 8 character long minimum." \
        "Also add numbers and special characters.")
        print("================================")

        password = input("\nEnter your password: ")

        passwordStrength, ratePassword, feedbackOnPassword = check_password_strength(password)

        print("\nPassword Strength:", passwordStrength)
        print("Score:", ratePassword, "/5")

        if feedbackOnPassword:
            print("\nSuggestions to improve your password:")
            for item in feedbackOnPassword:
                print("-", item)
        else:
            print("\nCongratulations! Your password satisfies all requirements.")

        print("\nChoose an option:")
        print("1. Check another password")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            continue

        elif choice == "2":
            print("\nThank you for using Password Strength Checker.")
            break

        else:
            print("\nInvalid Choice!!!")


if __name__ == "__main__":
    main()