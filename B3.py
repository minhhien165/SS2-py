# B3
number = int(input("Nhập một số nguyên: "))

if number % 3 == 0 and number % 5 == 0:
    print("chia hết cho cả 3 và 5")
elif number % 3 == 0:
    print("Chia hết cho 3")
elif number % 5 == 0:
    print("Chia hết cho 5")
else:
    print("Không chia hết cho cả 3 và 5")
