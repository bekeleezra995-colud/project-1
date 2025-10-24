city = "Addis Ababa"
year = 2025
print("I live in", city, "and the current year is", year)
print() 

first_name = "ethio"   
my_var = "Python"     
print("Valid variable names: first_name, my_var")
print()



a = 100       
b = "Python"   
c = 3.14       
d = True       
print(type(a))
print(type(b))
print(type(c))
print(type(d))
print()



first = input("Enter first name: ")
last = input("Enter last name: ")
full_name = first + " " + last
print("Hello,", full_name + "!")
print()


text = "Hello" + " World"
print(text)
print("The '+' joins two strings together.")
print()



print(7 + 3 * 2)   
print((7 + 3) * 2)
print(10 / 3)      
print(10 // 3)    
print(2 ** 3)     
print()


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
print()



number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")
print()


n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))

if n1 > n2:
    print("First number is greater")
else:
    print("Second number is greater")
# week 2 
students_data = [
    ("Alice", [85, 90, 78]),
    ("Bob", [65, 70, 58]),
    ("Charlie", [95, 100, 98]),
    ("David", [45, 55, 50]),
    ("Eva", [100, 100, 100])
]

def calculate_average(scores):
    return sum(scores) / len(scores)

averages = {}
for student in students_data:
    name, scores = student
    averages[name] = calculate_average(scores)

names = list(averages.keys())
i = 0
while i < len(names):
    name = names[i]
    avg = averages[name]
    if avg < 60:
        break
    print(name, avg)
    i += 1

for student in students_data:
    name, scores = student
    if all(score == 100 for score in scores):
        continue
    print(name, "not perfect scores")

passed = set()
failed = set()
for name, avg in averages.items():
    if avg >= 60:
        passed.add(name)
    else:
        failed.add(name)

improved = set()
for student in students_data:
    name, scores = student
    if scores[-1] > scores[0]:
        improved.add(name)

print("Passed:", passed)
print("Failed:", failed)
print("Improved:", improved)
