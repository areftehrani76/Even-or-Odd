print("="*60)
print("Welcome to the (even or odd) ")
print("="*60)
try:
    numbers = int(input("Enter your number: "))
    if numbers % 2 == 0:
        print("Even")
    elif numbers % 2 == 1:
        print("Odd")
    elif numbers == 0:
        print("Neither Even Nor Odd")
    else:
        print("Enter a positive number")
except ValueError:
    print("\n Enter a valid number ")