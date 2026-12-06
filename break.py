roll_numbers = [12345, 12346, 12347, 12348, 12349,]

while True:
    num = int(input("Enter your roll number: "))
    if num not in roll_numbers:
        print("Entered roll number doesn't exist. Try Again")
    else:
        print("Hello",num)
        break