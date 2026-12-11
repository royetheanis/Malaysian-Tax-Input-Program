#------------Import the functions--------
from operator import truediv

from functions import (
    register_users,
    login_user,
    calculate_tax,
    save_tax_record,
    view_tax_records,
    validate_input
)

# Display program title
print("======================================")
print("       MALAYSIAN TAX INPUT SYSTEM")
print("======================================")

#-------------Main Menu------------------

#Main program menu
while True:
    #Display menu options
    print("1. REGISTER USER")
    print("2. LOGIN USER")
    print("3. Exit")
    #Ask user to select an option
    choice=input("\nEnter your choice: ")
    #Register new user
    if choice=="1":
        register_users()
    # Login registered user
    elif choice == "2":
        user_id = login_user()

        # Continue if login is successful
        if user_id:

            # Display tax menu
            while True:
                print("\n===== TAX CALCULATION MENU =====")
                print("1. Calculate Income Tax")
                print("2. View Previous Tax Records")
                print("3. Logout")

                tax_choice = input("Enter your choice: ")

                # Calculate income tax
                if tax_choice == "1":

                    # Get annual income and tax relief
                    try:
                        income = float(input("Enter Annual Income (RM): "))
                        relief = float(input("Enter Total Tax Relief (RM): "))

                        # Validate user input
                        if validate_input(income, relief):

                            # Calculate tax
                            results = calculate_tax(income, relief)

                            # Display results
                            print("\n===== TAX RESULTS =====")
                            print(f"Chargeable Income: RM{results[0]:.2f}")
                            print(f"Tax Before Rebate: RM{results[1]:.2f}")
                            print(f"Tax Rebate: RM{results[2]:.2f}")
                            print(f"Final Tax Payable: RM{results[3]:.2f}")

                            # Save tax record
                            save_tax_record(user_id, income, relief, results)

                    except ValueError:
                        print("Please enter valid numbers!")

                # View previous tax records
                elif tax_choice == "2":
                    view_tax_records(user_id)

                # Logout
                elif tax_choice == "3":
                    print("Logged out successfully!")
                    break

                else:
                    print("Invalid choice!")

    #Exit program
    elif choice=="3":
        print("Thank you for using Malaysian tax system!")
        break
    #Handle invalid menu choice
    else:
        print("Invalid choice! Please try again!")
