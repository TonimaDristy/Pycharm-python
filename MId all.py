# Example Prints
print(10)
print(10.5)
print("Dristy")
print("01111111111111111")
# Python Program

print("DRISTY \n aiub")
print("\"Dristy\"")
print("we \t are")
print(input("Enter name:"))
print(input("Enter age:"))
print(input("Enter 1st number:"))

# Match Case Example
Month_number = int(input("Enter a number (1-12): "))

match Month_number:
    case 1:
        print("January")
    case 2:
        print("February")
    case 3:
        print("March")
    case 4:
        print("April")
    case 5:
        print("May")
    case 6:
        print("June")
    case 7:
        print("July")
    case 8:
        print("August")
    case 9:
        print("September")
    case 10:
        print("October")
    case 11:
        print("November")
    case 12:
        print("December")
    case _:
        print("Invalid month number!")
