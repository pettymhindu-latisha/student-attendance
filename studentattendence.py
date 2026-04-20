student_names = ("Petty", "john", "smith", "michael", "william")
name = input("Enter the name of the student: ")
if name in student_names:
    print(f"{name} is present in the class.")
else:    print(f"{name} is not present in the class.")