#take input from user
n = int(input("Enter the number of whose sum you want to find: "))
sum = 0
#for loop
for i in range (1, n+1):
    sum = sum+i
    print("sum is: ",sum)