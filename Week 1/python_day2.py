#for loops and while loops 

# for i in range(-11,1):
#     print(i)

# vowels count code --
# string_1 = 'Abhinay Mahajan'
# vowels='AEIOUaeiou'
# count = 0
# for char in string_1:
#     if char in vowels:
#         count += 1
# print(count)
# ---

'''factorials while loop. 
why? -  we need th condition true as num should always be more than 0: if this is true code will run.
'''
# num=int(input("Which numbers factorial you want to find: "))
# factorial=1

# while num > 0:
#     factorial *= num
#     num -= 1
# print(factorial)

'''
this will provide index startiung from 0 to the list.
'''
# for i, item in enumerate(["apple", "banana", "coconut"]):
#     print(i, item)

'''Functions, parameters and return values'''
# name = 'Abhinay'

# def greet(name, greeting='Hey'):
#     return f"{greeting}, {name}"

# print(greet(name))


#concatenation

# fname='abhinay'
# lname='mahajan'

# fullname = fname + " " + lname
# print(fullname)

# # we can combine 2 lists as well as tuples as well

# list1=[1,2,3]
# list2=[4,5,6]

# c_list = list1 + list2
# print(c_list)

# tuple1=(1,2,3)
# tuple2=(4,5,6)
# c_tuple = tuple1 + tuple2
# print(c_tuple)


# words = ['Python', 'is', 'awesome']
# sentence = " ".join(words)
# print(sentence)


#list to tuple and vice versa
list1 = ['apple', 'banana', 'orange']
tuple_list = tuple(list1)
print(tuple_list)

tuple1 = ('apple', 'banana', 'orange')
list_tuple = list(tuple1)
print(list_tuple)
