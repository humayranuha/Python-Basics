import os

# 1. Create and write to the file
with open("myfile.txt", "x") as f:
    f.write("This is the first line\n")
    f.write("This is the second line\n")

# 2. Read the file
with open("myfile.txt", "r") as f:
    print(f.read())

# 3. Read line by line
with open("myfile.txt", "r") as f:
    print(f.readline(), end="")
    print(f.readline(), end="")

# 4. Append to the file
with open("myfile.txt", "a") as f:
    f.write("this is appended\n")

# 5. Overwrite the file
with open("myfile.txt", "w") as f:
    f.write("the file will be overwritten")

# 6. Delete the file
if os.path.exists("myfile.txt"):
    os.remove("myfile.txt")
    
    
    
    

# import os

# # Create and write to the file
# f = open("myfile.txt", "x")
# f.write("This is the first line\n")
# f.write("This is the second line\n")
# f.close()

# # Read the whole file
# f = open("myfile.txt", "r")
# print(f.read())
# f.close()

# # Read line by line
# f = open("myfile.txt", "r")
# print(f.readline(), end="")
# print(f.readline(), end="")
# f.close()

# # Append to the file
# f = open("myfile.txt", "a")
# f.write("this is appended\n")
# f.close()

# # Overwrite the file
# f = open("myfile.txt", "w")
# f.write("the file will be overwritten")
# f.close()

# # Delete the file
# if os.path.exists("myfile.txt"):
#     os.remove("myfile.txt")