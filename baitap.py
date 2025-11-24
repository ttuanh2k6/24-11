# vd1
n = int(input("Nhập n: "))

for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)

# vd2
n = int(input("Nhập n: "))

tong = 0
for i in range(1, n + 1, 2):
    tong += i

print("Tổng các số lẻ từ 1 đến", n, "là:", tong)

# vd3
n = int(input("Nhập n: "))
dem = n // 3
print("Có", dem, "số chia hết cho 3 trong đoạn [1, {}].".format(n))

# vd4
count_negative = 0

for i in range(10):
    x = float(input(f"Nhập số thứ {i+1}: "))
    if x < 0:
        count_negative += 1

print("Có", count_negative, "số âm trong 10 số đã nhập.")

# vd5
n = int(input("Nhập số n (1–10): "))

if 1 <= n <= 10:
    print(f"Bảng cửu chương của {n}:")
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")
else:
    print("Vui lòng nhập số trong khoảng 1 đến 10!")


# vd6
n = int(input("Nhập n: "))

for i in range(1, n + 1):
    if i == 5:
        continue  # bỏ qua số 5
    print(i)


# vd7
n = int(input("Nhập n: "))
tong = 0

for num in range(2, n):
    # kiểm tra nguyên tố
    is_prime = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        tong += num

print("Tổng các số nguyên tố nhỏ hơn", n, "là:", tong)

# vd8
n = int(input("Nhập n: "))

mx = -10**18
mn = 10**18

for i in range(n):
    x = float(input(f"Số thứ {i+1}: "))
    mx = max(mx, x)
    mn = min(mn, x)

print("Lớn nhất:", mx)
print("Nhỏ nhất:", mn)

# vd9
n = int(input("Nhập số nguyên dương: "))
dem = 0
temp = n

while temp > 0:
    temp //= 10
    dem += 1

print(n, "có", dem, "chữ số.")

# vd10
n = int(input("Nhập n: "))

a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b

# vd11
n = int(input("Nhập số: "))

tong = 0
for i in range(1, n):
    if n % i == 0:
        tong += i

if tong == n:
    print(n, "là số hoàn hảo.")
else:
    print(n, "không phải số hoàn hảo.")

# vd12
s = input("Nhập chuỗi: ")

letters = 0
digits = 0

for ch in s:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1

print("Chữ cái:", letters)
print("Chữ số:", digits)

# vd13
n = int(input("Nhập n: "))

for i in range(1, n + 1):
    print("*" * i)

# vd14
s = input("Nhập chuỗi: ").lower()
vowels = "aeiou"
count = 0

for ch in s:
    if ch in vowels:
        count += 1

print("Số nguyên âm:", count)

# vd15
n = int(input("Nhập n: "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# vd16
n = int(input("Nhập n: "))
for i in range(n):
    print("*" * (2*i + 1))


n = int(input("Nhập n: "))
for i in range(n):
    print(" " * (n - i) + "*" * (2*i + 1))


n = int(input("Nhập n: "))
for i in range(n):
    print(" " * i + "*" * (2*(n-i) - 1))

# vd17
for num in range(1, 1000):
    s = str(num)
    tong = sum(int(ch)**len(s) for ch in s)
    if tong == num:
        print(num)

# vd18
n = int(input("Nhập số: "))
rev = 0
temp = n

while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10

print("Số đảo ngược:", rev)

# vd19
n = int(input("Nhập số: "))
temp = n
rev = 0

while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10

if rev == n:
    print("Đối xứng")
else:
    print("Không đối xứng")

# vd20
while True:
    print("\n===== MENU =====")
    print("1. Tính tổng 1 → n")
    print("2. Tính giai thừa n")
    print("3. In Fibonacci n số")
    print("0. Thoát")

    choice = int(input("Chọn: "))

    if choice == 1:
        n = int(input("Nhập n: "))
        print("Tổng =", n*(n+1)//2)

    elif choice == 2:
        n = int(input("Nhập n: "))
        fact = 1
        for i in range(1, n+1):
            fact *= i
        print("Giai thừa =", fact)

    elif choice == 3:
        n = int(input("Nhập n: "))
        a, b = 0, 1
        for _ in range(n):
            print(a, end=" ")
            a, b = b, a + b
        print()

    elif choice == 0:
        break

    else:
        print("Lựa chọn không hợp lệ!")