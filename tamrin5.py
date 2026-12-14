for i in range(1, 10):
    for j in range(1, 10):
        print(i * j, end="\t")
    print()



n = 5

for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))

for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (2 * i - 1))



num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

prime_numbers = []

for num in range(num1 + 1, num2):
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            prime_numbers.append(num)

print(prime_numbers)


num = int(input("Enter a number: "))

i = 1
sum = 0

while i < num:
    if num % i == 0:
        sum += i
    i += 1

if sum == num and num > 0:
    print("Perfect Number")
else:
    print("Not Perfect Number")



n = int(input("Enter a number: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b




num = int(input("Enter a number: "))

reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

print(reverse)