try:
    source=input("Enter source file name: ")
    destination=input("Enter destination file name: ")
    f1=open(source,"r")
    data=f1.read()
    f2=open(destination,"w")
    f2.write(data)
    f1.close()
    f2.close()
    print("File copied successfully!")
except FileNotFoundError:
    print("Error:Source file not found.")
except PermissionError:
    print("Error:Permission denied.")
except Exception as e:
    print("Unexpected error occured:",e)