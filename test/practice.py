#print (2.50*400)
name = input("Enter your name: ")
print("Hello, " + name + "! Welcome to the program.")
mathematicsmarks = float(input("Enter your mathematics marks:"))
MathMark = float(mathematicsmarks)
physicsmarks = float(input("Enter your physics marks:"))
phycMark = (physicsmarks)
average = (MathMark + phycMark) / 2
print(f"Your average marks are:{average} " )
if average >=40:
    print("You have passed the exam.")
else:
    print("You have failed the exam.")   