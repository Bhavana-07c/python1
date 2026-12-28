numbers = []

for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)

print("\n--- Number Analysis ---")

for num in numbers:
    if num > 0:
        print(num, "is Positive")

    elif num < 0:
        print(num, "is Negative")

    else:
        print(num, "is Zero")

print("Analysis completed!")