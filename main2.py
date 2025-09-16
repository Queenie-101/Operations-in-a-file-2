#Check if a file exists
import os
if os.path.exists("dummy.txt"):
    print("The file exists hence deleting it")
    #Remove the file
    os.remove("dummy.txt")
else:
    print("The file does not exist")