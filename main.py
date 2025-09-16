#Open the file using the with() function
with open("dummy.txt","x") as file:
    #Write content letter in file
    file.write("Lorem ipsum dolor sit amet, consectetur adipiscing elit.")
    file.write("Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.")
    file.write("Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat.")
    file.write("Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur.")
    file.write("Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.")
#Close the file
file.close()