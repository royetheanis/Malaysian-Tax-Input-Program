import pandas as pd
import os

def register_users():
    """Register a new user and save their details in user.csv."""

    print("\n====USER REGISTRATION====")

    user_id=input("Enter User ID: ").strip()
    ic_number=input("Enter 12-digit IC Number: ").strip()

    #Validate User ID
    if user_id == "":
        print("User ID cannot be empty.")
        return False

    #Validation IC Number
    if not ic_number.isdigit() or len(ic_number)!=12:
        print("Invalid IC Number. Please enter exactly 12 digits.")
        return False

    #Read existing users
    if os.path.exists("user.csv"):
        users_df = pd.read_csv("user.csv", dtype=str)
    else:
        users_df = pd.DataFrame(
            columns=["User ID", "IC Number"]
        )

    #Check whether User ID already exists
    if user_id in users_df["User ID"].values:
        print("User ID already registered.")
        return False

    #Add new user
    new_user=pd.DataFrame([{
        "User ID": user_id,
        "IC Number": ic_number
    }])

    users_df=pd.concat(
        [users_df,new_user],
        ignore_index=True
    )

    #Save to CSV
    users_df.to_csv("user.csv", index=False)

    print("Registration successful!!!")
    print("Your Password is the last 4 digits of your IC Number.")

    return True

#----------------login_user----------------

def login_user():
    print("\n====USER LOGIN====")

    user_id=input("Enter User ID: ")
    password=input("Enter Password: ")

    users=pd.read_csv("user.csv", dtype=str)

    user=users[users["User ID"] == user_id]

    if user.empty:
        print("User ID not registered.")
        return False

    ic_number=user.iloc[0]["IC Number"]

    if password==ic_number[-4:]:
        print("Login successful!!!")
        return user_id
    else:
        print("Incorrect password.")
        return False

#----------Calculate_tax-------------

# Function to calculate Malaysian income tax (YA 2026)
def calculate_tax(annual_income, tax_relief):

    # Calculate chargeable income
    chargeable_income = max(0, annual_income - tax_relief)

    # Initialise tax amount
    tax = 0

    # Define YA 2026 progressive tax brackets
    tax_brackets = [
        (5000, 0),
        (15000, 0.01),
        (15000, 0.03),
        (15000, 0.06),
        (20000, 0.11),
        (30000, 0.19),
        (300000, 0.25),
        (200000, 0.26),
        (1400000, 0.28)
    ]

    # Store the remaining chargeable income
    remaining_income = chargeable_income

    # Calculate tax for each tax bracket
    for bracket, rate in tax_brackets:

        # Find the income taxed in this bracket
        taxable = min(remaining_income, bracket)

        # Calculate tax for this bracket
        tax += taxable * rate

        # Deduct the processed income
        remaining_income -= taxable

        # Stop when all income has been processed
        if remaining_income <= 0:
            break

    # Apply 30% tax rate for income above RM2 million
    if remaining_income > 0:
        tax += remaining_income * 0.30

    # Store tax before rebate
    tax_before_rebate = tax

    # Check eligibility for RM400 individual tax rebate
    if chargeable_income <= 35000:
        tax_rebate = min(400, tax_before_rebate)
    else:
        tax_rebate = 0

    # Calculate final tax payable
    final_tax = max(0, tax_before_rebate - tax_rebate)

    # Return all four calculated results
    return chargeable_income, tax_before_rebate, tax_rebate, final_tax

#---------Save_tax_record-----------

# Function to save tax calculation records into CSV
def save_tax_record(user_id, annual_income, tax_relief, results,test_case_id=None):

    # Get the calculated tax results
    chargeable_income, tax_before_rebate, tax_rebate, final_tax = results

    # Create a dictionary containing tax information
    tax_record = {
        "User ID": user_id,
        "Test Case ID":test_case_id if test_case_id else "N/A",
        "Year of Assessment": 2026,
        "Annual Income": annual_income,
        "Total Tax Relief": tax_relief,
        "Chargeable Income": chargeable_income,
        "Tax Before Rebate": tax_before_rebate,
        "Tax Rebate": tax_rebate,
        "Final Tax Payable": final_tax
    }

    # Convert dictionary into a pandas DataFrame
    new_record = pd.DataFrame([tax_record])

    # Read existing tax records
    if os.path.exists("tax_records.csv"):
        records = pd.read_csv("tax_records.csv")
    else:
        records = pd.DataFrame(columns=new_record.columns)

    # Add new tax record
    records = pd.concat([records, new_record], ignore_index=True)

    # Save all records into CSV
    records.to_csv("tax_records.csv", index=False)

    # Display confirmation message
    print("Tax record saved successfully!")

#------------View_tax_Records-----------

#Function to view previously saved tax records
def view_tax_records(user_id):

    # Check whether tax_records.csv exists
    if not os.path.exists("tax_records.csv"):
        print("No tax records found!!!")
        return

    #Read tax records from csv
    records = pd.read_csv("tax_records.csv")

    #Filter records belonging to the current user
    user_records = records[records["User ID"] == user_id]

    #Check whether the user has any records
    if user_records.empty:
        print("No previous tax records found!!!")
        return

    #Display the user's tax records
    print("\n====PREVIOUS TAX RECORDS====")
    print(user_records.to_string(index=False))

#---------------validate_input----------

#Function to validate annual income and tax relief
def validate_input(annual_income, tax_relief):

    # Check whether income is a positive number
    if annual_income < 0:
        print("Incorrect annual income!!!")
        return False
    # Check whethertax relief is a positive number
    if tax_relief < 0:
        print("Incorrect tax relief!!!")
        return False
    # Check whether tax relief exceeds annual income
    if tax_relief > annual_income:
        print("Tax relief cannot exceed annual income!!!")
        return False

    #Display success message
    print("Input is valid!!!")
    return True
