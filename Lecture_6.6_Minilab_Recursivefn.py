
## Recursive Function to Calculate Factorial
## 5*4*3*2*1 - Factorial of 5 is 120

def factorial(n):
    if n == 0 or n == 1:                  
        return 1
    else:                                 
        return n * factorial(n - 1)
num = int(input("Enter a number to calculate its factorial: "))
result = factorial(num)
print("Factorial of", num, "is:", result)


