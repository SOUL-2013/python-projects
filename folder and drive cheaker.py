import os                                # built in python module for interacting with the operating system
directory_path = "/"                     # location of the folder you want to list the contents of.
contents = os.listdir(directory_path)    # get the list of items in the directory
for item in contents:        
    print(item)                          # print each item in the directory or folder.
