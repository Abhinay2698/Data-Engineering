# if we want to import sys date we can import inbuilt function of python 
from datetime import datetime


# birth_year = int(input("Enter your birth year: "))
# current_year = date.today().year # here we are using current date year 
# current_year=int(current_year)
# age = current_year - birth_year
# print("Your age is ", age)


# need to calculate the days between two input dates
start_date = input("Enter the start date in format 'yyyy-mm-dd': ")
end_date = input("Enter the end date in format 'yyyy-mm-dd': ")

#converting string into datetime object
start = datetime.strptime(start_date, "%Y-%m-%d")
end = datetime.strptime(end_date, "%Y-%m-%d")


diff = (end - start).days
print("Number of days are ", diff)
