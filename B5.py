# B5
number = int(input("Nhập một số nguyên dương N: "))
if number <= 0:
    print("Vui lòng nhập số nguyên dương")
else:
    numberstr = str(number)
    reversedNum = ""
    for i in range(len(numberstr)-1, -1, -1):
        reversedNum += numberstr[i]
    if numberstr == reversedNum:
        print(f"{number} là số đối xứng")
    else:
        print(f"{number} không phải là số đối xứng")
