#print (2.50*400)
name = input("Enter your name: ")
print("Hello, " + name + "! Welcome to the program.")
mathematicsmarks = float(input("Enter your mathematics marks:"))
MathMark = float(mathematicsmarks)
physicsmarks = float(input("Enter your physics marks:"))
phycMark = (physicsmarks)
#average = (MathMark + phycMark) / 2
#print(f"Your average marks are:{average} " )
if 0 <=MathMark <=100 and 0 <= phycMark <= 100: 
    average = (MathMark + phycMark) / 2
    print(f"You attained an average of: {average}")
    if average >= 90 and average <= 100:
        print("You attained an A grade.")
    elif average <= 80 and average > 70:
        print("You attained a B grade.")
    elif average <= 60 and average > 50:    
        print("You attained a C grade.")
    elif average <= 50 and average > 40:
        print("You attained a D grade.")
    elif average <= 40:
        print("You failed the exam and attained an E grade.")
else:
    print("You marks are invalid. Please enter marks between 0 and 100.")  