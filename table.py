
def factorial(n):
    if n == 0:
        return(1)
    if n < 0:
        return(0)
    return(n * factorial(n-1))

n = int(input("N -> "))

print(factorial(n))
