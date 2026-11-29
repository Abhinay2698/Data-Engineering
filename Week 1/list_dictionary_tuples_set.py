
# #list
# my_list = [1,2,3,'apple','banana',True]
# print(my_list)
# my_list.append("lemon") # append list at end with lemon

# my_list.extend([4, 5]) # extend the list with 4 and 5 at the end
# print(my_list)

# #index 
# my_list.insert(3, 'papaya') #insert at 3rd index  
# print(my_list)
# my_list.pop(6) # removed 6th index of true in the list
# print(my_list)

# print(my_list[-1])

# #slice operation
# sub_list = my_list[2:5]
# print(sub_list)

# #check if element exists in the list

# print("banana" in my_list) # checks using IN operator returns boolean

# Dictionary {} 
# my_dict = {"name": "Abhinay", "age": 28, "city": "Pune"}
# print(my_dict["name"])

# print(my_dict.get("state", "NA"))

# my_dict["age"] = 29

# print(my_dict)

# my_dict["country"] = 'India'
# print(my_dict)

# # iterate through dict

# for k,v in my_dict.items():
#     # print(k,v)
#     print(f"{k}: {v}")


###tuples cannot be modified ()

fruits = ('apple', 'banana', 'orange', 'cherry', 'grapes')
# print(fruits[-1])

# print(fruits[1:])
# print(fruits[:3])

#repeated tuples
repeated = (1, 2) * 5
# print(repeated)
# print(2 in repeated)

# print(repeated.count(2)) # find count of 2 in teh tuple

num = (1,2,3,4,5,6)
# print(max(num))
# print(min(num))
# print(sum(num))


# sets unordered collection of unique items / no duplicates

my_set = {1,2,3,4,5,4,5,6, 'apple','banana', False}
# print(my_set)

dup_list = [1,2,3,4,5,3,4,5,5,6]
a_set = set(dup_list)
# print(a_set)


my_set.add("orange")
# print(my_set)

my_set.remove(False)  # removes item -  this will throw error if item not present
# print(my_set)

my_set.discard('apple') # it will also remove but NOT show error if element not present
# print(my_set)


# set operations

set1 = {1,2,3}
set2 = {3,4,5}

#union
union_set = set1.union(set2)  # also union can be written by pipe '|'
# print(union_set)  

#intersection

intersect = set1.intersection(set2) # also written by  set1 & set2
# print(intersect)

# difference
diff_set = set1.difference(set2) # set1 - set2
print(diff_set)

box1= {'car', 'ball', 'doll', 'robot'}
box2 = {'doll', 'robot', 'train'}

unique_s = box1 -box2
print(unique_s)
