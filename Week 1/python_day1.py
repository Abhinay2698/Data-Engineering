# data types in python # string, number, boolean, list, tuple, dictionary
name = 'Abhinay'   # string
age = 28           # int
height = 5.8       # float
is_student = True  # bool
nothing = None     # NoneType
type(age)

print(name)

num=10
num2=20.5

fruits=['apple','banana','mango']

fruits[1] = 'orange'
print(fruits)

s = 'Hello, World!'
# print(s.lower())
# print(s.upper())
# print(s.split(','))
# print(s.strip())
s=s.replace('World', 'Python')
print(s)
print(f"{name} is {age} years old and his height is {height} feet.")


#list (ordered and mutable)

nbr = [1, 2, 3, 4, 5]
nbr.append(6)

nbr.remove(3)
nbr.insert(3,7)

nbr.pop()
nbr.sort()
nbr.reverse()
nn=nbr[1:3]
# print(nbr)
# print(nn)
# print(len(nbr))
# print(len(nn))


# set (unordered and mutable)
my_set = {1, 2, 3, 4, 5}
my_set.add(6)
my_set.remove(3)
my_set.discard(10)  # does not raise an error if the element is not found
# print(my_set)

a={1,2,3}; b={3,4,5}
# print(a|b)  # union
# print(a&b)  # intersection
# print(a-b)  # difference
# print(a^b)  # symmetric difference

# dictionaries (unordered and mutable)
d={'name':'Abhinay', 'age':28}      
d['city'] = 'Pune'
u_d=d.get('zip','NA')
# print(d)
# print(u_d)
for k,v in d.items():
    print(k,v)
# print(d.keys())

# conditional statements
x = int(input("Enter your score: "))

if x >= 90:
    print("Grade A")
elif x >= 75:
    print("Grade B")
else:
    print("Grade C")
label = 'Pass' if x >=40 else 'Fail'
print(label)