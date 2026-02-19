#Write a program that takes a number n as input and calculates the sum of all numbers from 1 to n
n=int(input("Enter a number: "))
total = 0
for i in range(1, n+1):
    total += i
print(total)
