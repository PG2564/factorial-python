def factorial(p):
    if p == 0:
        return 1
    else :
        return p * factorial(p-1)
    
num = int(input("Enter your number to check the factorial:"))

print("the factorial result is:",factorial(num))