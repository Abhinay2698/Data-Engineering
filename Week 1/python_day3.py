'''Conditional statements if/elif/else'''

# write a code for even odd with if else ladder

# num = int(input("Enter  a number to check if its Even or Odd: "))

# if num % 2 == 0:
#     print("Number is Even")
# else:
#     print("Number is Odd")

################################

#fizz Buzz code

# n = int(input("Enter the number: "))

# for num in range(1, n+1):
#     if num % 3 == 0 and num % 5 == 0:
#         print('FizzBuzz')
#     elif num % 3 == 0:
#         print('Fizz')
#     elif num % 5 == 0:
#         print('Buzz')
#     else:
#         print(num)


##########################3

#Loops for loops and while loop 
#for ' iterator ' in ' your list/range '

# for i in range(1, 11):
#     print(i)

# fruits = ['apple', 'banana', 'orange', 'grape']
# for fruit in fruits:
#     print(fruit)

# word = 'Python'
# for char in word:
#     print(char)


# palin = 'racecar'
# rev = palin[::-1]

# if palin == rev:
#     print("Palindrome")
# else:
#     print('not a palindrome')

# print('-------------')

# my_dict = {'name':'Abhinay', 'age':28, "city":'Pune', 'country':'India'}

# for val in my_dict.values():
#     print(val)

# print('-------------')

# for key, val in my_dict.items():
#     print(key, val)


'''while loop -  keeps running till the condition is true'''

# n=1
# while n <= 5:
#     print(n)
#     n += 1

# list1 = ['apple', 'banana', 'orange', 'grape']

# i=0

# while list1[i] != 'orange':
#     print(list1[i])
#     i += 1


## Nested for loop 

# for i in range(1, 4): # outer loop
#     for j in range(1, 5): #inner loop
#         print(f"i = {i}, j ={j}")


## multiplication table via  nested for loop
'''
1 x 1 = 1
1 x 2 = 2
1 x 3 = 3
'''
for i in range(1, 6): # outer loop rows
    for j in range(1, 6): # inner loop for columns
        print(f"{i} X {j} = {i * j}")
    print() ## this will add an gap in the outputs of every outer layer
