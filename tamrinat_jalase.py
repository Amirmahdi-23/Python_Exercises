number = int(input("please enter a number : "))
summ = 0
i = 1
while i < number  :
    if number % i == 0:
        summ+=i
    i+=1
if summ == number :
    print(f"{number} is perfect")
else:
    print(f"{number} is not perfect")