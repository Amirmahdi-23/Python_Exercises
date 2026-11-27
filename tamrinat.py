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