#Write a program that takes a list of numbers and prints only the even numbers
numbers = [1,2,3,4,5,6,7,8]
result = []
for number in numbers:
    if number % 2 == 0:
        result.append(number)
print(result)