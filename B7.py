# B7
a = int(input("Nhập một số nguyên a: "))
b = int(input("Nhập một số nguyên b: "))

if a <= 1 or b <= 1:
    print("Vui lòng nhập số nguyên dương > 1")
else:
    if a > b:
        a, b = b, a
    is_prime = True
    for i in range(a, b + 1):
        for j in range(2, int(i**0.5) + 1):
            if i % j == 0:
                is_prime = False
                break
        if is_prime:
            print(i, end=" ")
        is_prime = True
