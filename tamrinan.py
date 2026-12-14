grade=input("please enter yuor grade : ").upper()

if grade == "A":
    print("17 ela 20")

elif grade == "B":
    print("14 ela 17")

elif grade == "C":
    print("12 ela 14")

elif grade == "D":
    print("0 ela 10")

else:
    print("you entered an incorrect grade")






numbers = []

for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)

print("bozorg:", max(numbers))
print("kochak:", min(numbers))








num = int(input("Enter a number: "))
sum = 0

for i in range(1, num):
    if num % i == 0:
        sum += i

if sum == num:
    print("Perfect Number")
else:
    print("Not Perfect Number")






colors = ["crimson", "blue", "yellow", "blue", "green"]

reverse_colors = []

for i in range(len(colors)-1, -1, -1):
    reverse_colors.append(colors[i])

print(reverse_colors)
