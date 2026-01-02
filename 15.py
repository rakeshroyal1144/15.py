numbers = [12, 45, 3, 98, 7, 34, 21]
count = 0

for n in numbers:
    print(n)
    if n > 30:
        print("Greater than 30:", n)
        count += 1

print("Count of numbers greater than 30:", count)
