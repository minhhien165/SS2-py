# B4
number = int(input("Nhập một số nguyên dương N: "))

if number <= 0:
    print("Vui lòng nhập số nguyên dương")
else:
    count = 0
    for i in range(1, number + 1):
        count += i
    print(f"Tổng: {count}")
