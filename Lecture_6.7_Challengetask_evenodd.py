

## Challege task for Lecture 6.7 - Even or Odd
def odd_even(num):
    if num  == 0:
            return "Zero"
    elif num % 2 == 0:
        return "Even"
    else:
        return "Odd"
result = odd_even(int(input("Enter a number to check if it is even or odd: ")))
print("The number is:'", result)

