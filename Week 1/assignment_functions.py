'''write function greet_user with name as an input'''

# def greet_user(name):
#     print(f"Hello {name}, Welcome to python course.")
# greet_user('Abhinay')

'''Calculate area of a rectangle with 2 arguments'''

def calc_area(a, b):
    area = a * b
    return area
result = calc_area(5,6)
print(result)

''' 3 arguments name, age, city in functions'''
def person_details(name, age, city):
    print(f"My name is {name}, I am {age} years old, and I live in {city}.")
person_details('Abhinay', 28, 'Pune')

'''Use the map() function to square all numbers in the list [1, 2, 3, 4, 5]'''

numbers = [1, 2, 3, 4, 5]
doubled_list = map(lambda x: x ** 2, numbers)
print(list(doubled_list))

'''lambda function which returns square of the number'''

square = lambda x: x**2
print(square(8))


'''celcius to farenheit using lambda function'''

temps_in_celsius = [0, 20, 30, 40]
temps_in_farenheit = map(lambda c: c * 9/5 + 32, temps_in_celsius)
print("Temperature in Farenheit:",list(temps_in_farenheit))


