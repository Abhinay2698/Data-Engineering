'''lambda functions 
syntax = lambda parameters: expression
lambda is an anonymous functions which helps us to write function in single line
'''
# double = lambda x: x * 2
# print(double(5)) # double is a variable until we write lambda - then it becomes function

# add = lambda a, b: a + b
# print(add(5, 6))

# is_even = lambda num: num % 2== 0
# print(is_even(7))

#### MAP function -- applies given function to each item of an iterable(list, tuple, dict)
# also returns teh iterator by result

#map(function, iterable, ....) --syntax

numbers = [1,2,3,4,5]
# result = []
# for i in numbers:
#     result.append(i * 2)  here we need to write 3 lines of code
# print(result)

## using map() functions we can write it like this

result = list(map(lambda x: x * 2, numbers))
print(result)

## Uppercase using map()
fruits = ['apple', 'banana', 'cherry']
uppercase_fruits = list(map(str.upper, fruits))
print(uppercase_fruits)

