'''File rerading 
format -->  
file = open("filename", "mode")
'''
## read mode 'r'
# file = open("sample.txt", "r")
# content = file.read()
# print(content)
# file.close()

## write in file 'w'

# file = open("sample.txt", "w")
# file.write("This is line is written by python code")
# file.close()

# Append in file 'a'

# file = open("sample.txt", 'a')
# file.write("\nThis text append via python")
# file.close()

### exclusive creation mode 'x'
# try:
#     file = open('sample_1.txt', 'x')
#     file.write("This checks if file exists already or not")
#     file.close()
# except FileExistsError:
#     print("File already exists")

# read binary 'rb' - image, video file
# file = open('asset-ALLOC.png', 'rb')
# data = file.read()
# print(data)
# file.close()

# read and write 'r+'
# file = open('sample.txt', 'r+')
# content = file.read()
# print(content)
# file.write("\nAdding new line")
# file.close()

# write and read 'w+'

file = open('sample.txt', 'w+')
file.write("This will overwrite the text")
file.seek(0)  # this will put the cursor on the 0th position onceit written the text.
content = file.read()
print(content)
file.close()




