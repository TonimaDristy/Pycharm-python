people_ages = {
    "Mili": 25,
    "Milo": 30,
    "Mini": 35,
    "Miki": 40,
    "Lily": 45
}

name = input("Enter a name to get the corresponding age: ")
print(people_ages.get(name, "Name not found"))

numbers = [12, 15, 18, 20, 23, 28, 31]
even_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
print("Even numbers:", even_numbers)

marks = float(input("Enter the marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "F"

print("The grade is:", grade)

