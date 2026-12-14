## duplicates 
# numbers = [5, 10, 5, 20, 10, 30, 40, 40]
# duplicates = set()

# seen = set()
# for num in numbers:
#     if num in seen:
#         duplicates.add(num)
#     else:
#         seen.add(num)
# print(duplicates)

### word frequency

# words = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple']

# frequency = {}

# for word in words:
#     if word in frequency:
#         frequency[word] += 1
#     else:
#         frequency[word] = 1
# print(frequency)

## find second highest number

# numbers = [100, 50, 200, 150, 200, 100]

# unique_numbers = set(numbers)

# sorted_numbers = sorted(unique_numbers)

# print(sorted_numbers[-2])

## dict of two key value pair

# employees = [{'id': 1, 'name': 'A'}, {'id': 2, 'name': 'B'}]

# employee_data = {
#     emp["id"]: emp["name"]
#     for emp in employees
# }
# print(employee_data)

## unique records filtering 
# records = [{'id': 1}, {'id': 2}, {'id': 1}, {'id': 3}]

# unique_rec = []
# seen_id = set()

# for rec in records:
#     if rec['id'] not in seen_id:
#         unique_rec.append(rec)
#         seen_id.add(rec['id'])
# print(unique_rec)

## max frequency

# numbers = [2, 3, 2, 4, 3, 2, 5, 3, 3]

# frequency = {}
# for num in numbers:
#     if num in frequency:
#         frequency[num] += 1
#     else:
#         frequency[num] = 1

# max_freq = max(frequency, key = frequency.get)
# print(max_freq)


# factorial
# num = int(input("Enter number for factorial: "))
# factorial = 1

# while num > 0:
#     factorial *= num
#     num -= 1
# print(factorial)

# string1 = input("Enter word for finding vowels: ")
# vowels = 'AEIOUaeiou'
# count = 0

# for i in string1:
#     if i in vowels:
#         count += 1
# print(count)


# def nums():
#     name=input("enter name: ")
#     age= int(input("Enter age: "))
#     return f"Hey, my name is {name} and I am {age} years old "
# print(nums())


# Concatenation

# fname = 'Abhinay'
# lname = 'Mahajan'

# full_name = fname + ' ' + lname
# print(full_name)

# to form a sentence with the list of words:

# words = ['Python', 'is', 'good']
# Joints = ' '.join(words)
# sentence = Joints + '.'
# print(sentence)


# calculate temp in farenheit from the given input
# temp_in_celcius = float(input("Enter celcius temperature: "))
# temp_in_farenheit = lambda c: c*9/5 + 32
# print("temperature in farenheit: ",temp_in_farenheit(temp_in_celcius))


# fruits = ['apple', 'banana', 'orange', 'grape']
# for fruit in fruits:
#     if fruit == 'orange':
#         continue
#     print(fruit)

# my_dict = {'name':'Abhinay', 'age':28, "city":'Pune', 'country':'India'}

# for val in my_dict.keys():
#     print(val)


# fruits = ['apple', 'banana', 'orange', 'grape']

# i = 0
# while fruits[i] != 'orange':
#     print(fruits[i])
#     i += 1

 
## create a multiplication table 

# for i in range(17, 20):
#     for j in range(1, 11):
#         print(f"{i} X {j} = {i*j}")
#     print()

# def name():
#     print(f"My name is Abhinay")
# name()

# def add(a, b):
#     sum = a + b
#     return sum
# result = add(2, 5)
# print(result)

# numbers = [5, 10, 5, 20, 10, 30, 40, 40, 10, 30]
# duplicates = set()
# seen = set()

# for num in numbers:
#     if num in seen:
#         duplicates.add(num)
#     else:
#         seen.add(num)
# print(sorted(duplicates))


# file =  open('EXCEL_EXPORT_READY.txt', 'r')
# content = file.read()
# print(content)
# file.close()

# try:
#     file = open('sample.txt', 'x')
#     file.write("This file is newly created")
#     file.close()
# except FileExistsError:
#     print("File already exists")

import csv
from tabulate import tabulate 
# with open('SCRIPT_LIST.csv', 'r', encoding='utf-8', newline='') as file:
#     result = csv.reader(file)
#     next(result)
#     for row in result:
#         print(row[0:3])

with open('SCRIPT_LIST.csv', 'r', encoding='utf-8', newline='') as file:
    result = csv.reader(file)
    headers = next(result)
    rows = list(result)
    filtered_rows = (row[:3] for row in rows[:5])
    filtered_header = headers[0:3]
    # for row in result:
    #     print(row[0:3])
print(tabulate(filtered_rows, headers=filtered_header, tablefmt='grid'))


