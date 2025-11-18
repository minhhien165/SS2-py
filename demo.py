# Toán tử số học
firstNumber = 10
secondNumber = 5
# firstNumber = int(input("enter first number: "))
# secondNumber = int(input("enter second number: "))

print(f"{firstNumber} + {secondNumber} = {firstNumber + secondNumber}")
print(f"{firstNumber} - {secondNumber} = {firstNumber - secondNumber}")
print(f"{firstNumber} * {secondNumber} = {firstNumber * secondNumber}")
print(f"{firstNumber} / {secondNumber} = {firstNumber / secondNumber}")
print(f"{firstNumber} // {secondNumber} = {firstNumber // secondNumber}")
print(f"{firstNumber} % {secondNumber} = {firstNumber % secondNumber}")
print(f"{firstNumber} ** {secondNumber} = {firstNumber ** secondNumber}")

# Toán tử gán

# Toán tử Logic (and, or, not)
print(firstNumber > 4 and secondNumber > 5)
print(firstNumber > 4 or secondNumber > 5)

# Cấu trúc điều khiển 
if firstNumber > 10 or firstNumber < 0:
    print("Số không hợp lệ")
if firstNumber >= 8:
    print("Học lực giỏi")
elif secondNumber >= 6.5:
    print("Học lực khá")
elif firstNumber >= 5:
    print("Học lực trung bình")
else:
    print("Học lực yếu")

# Toán tử 3 ngôi
condition = True if firstNumber > 5 else False
print("condition", condition)

# trong Python có các giá trị nào mặc định là False: "", 0, 0.0, [], None
if None:
    print("True")
else:
    print("False")

# Vòng lặp
# Vòng lặp for
cources = ["Java", "Python", "C++", "JavaScript"]
companyName = "Rikkei Academy"

for element in cources:
    print("Element", element)

for element in companyName:
    print(f"{element}", end=" ")

print("")
for element in range(1, 6, 2):
    print(element, end=" ")

print("")
# Duyệt ngược mảng
for element in range(len(cources)-1, -1, -1):
    print(cources[element], end=" ")

print("")
# Vòng lặp while
count = 0
while count <= 10:
    count += 1
    if count == 5:
        pass  # placeholder
    print(count)