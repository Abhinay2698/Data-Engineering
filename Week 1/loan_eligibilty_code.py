'''this is a simple conditional statement code we have developed to get eligibility for loan.
we have added nested conditionsl
'''
age = int(input("Enter your age: "))
income = int(input("Enter your monthly income: "))

is_eligible = age >= 18 and income >= 30000
if is_eligible == True:
    print("You are eligible for loan!")
    loan_amount = (income * 15) - income * 0.10 
    print(f"You are eligible for a loan amount of {loan_amount}")
else:
    print("Sorry, you are not eligible for loan.")



