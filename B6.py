# B6
number = int(input("Nhập 1 số nguyên dương n: "))
if number <= 0:
    print("Vui lòng nhập số nguyên dương")
else:
    num = 1
    for i in range(number, 0, -1):
        num *= i
    print(f"Giai thừa của {number} là: {num}")
