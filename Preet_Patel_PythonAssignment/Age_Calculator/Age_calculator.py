from datetime import datetime

def age_calculator():
    try:
        # To take output from the user
        birth_input = input("Enter your birth date (mm/dd/yyyy): ").strip()

        # To throw the error to invalid Date
        try:
            birth_date = datetime.strptime(birth_input, "%m/%d/%Y")
        except ValueError:
            print("Invalid date format or invalid date. Please use mm/dd/yyyy.")
            return

        # To calculate the age
        today = datetime.today()
        age = today.year - birth_date.year

        # To prevent wrong age output
        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1

        # To convert date in european format
        european_format = birth_date.strftime("%d/%m/%Y")

        # final output
        print(f"\n You are {age} years old.")
        print(f" Your birthdate in European format is: {european_format}")

    except Exception as e:
        print(" An unexpected error occurred:", e)

# to run the program
age_calculator()
