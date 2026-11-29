
#list
my_list = [1,2,3,'apple','banana',True]
print(my_list)
my_list.append("lemon") # append list at end with lemon

my_list.extend([4, 5]) # extend the list with 4 and 5 at the end
print(my_list)

#index 
my_list.insert(3, 'papaya') #insert at 3rd index  
print(my_list)
my_list.pop(6) # removed 6th index of true in the list
print(my_list)

print(my_list[-1])

#slice operation
sub_list = my_list[2:5]
print(sub_list)

#check if element exists in the list

print("banana" in my_list) # checks using IN operator returns boolean

