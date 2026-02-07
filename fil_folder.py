import os
folders =input("Enter the folders to search for files, separated by commas: ").split()
for folder in folders:

    try:
        files = os.listdir(folder)
    except FileNotFoundError:
        print(f"Error: Folder '{folder}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied to access folder '{folder}'.")
        break
    else:
        
        print(f"Files in folder '{folder}': {files}")
        for file in files:
            print(f"File: {file}")
