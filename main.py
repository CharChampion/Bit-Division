dividend = int(input("Enter your first number to divide: "))
divisor = int(input("Enter the number you want to divide by: "))

quotient=0

while dividend >= divisor:
    tempo = divisor
    multiple = 1
    while dividend >= (tempo << 1):
        tempo = tempo << 1
        multiple = multiple << 1
    dividend -= tempo
    quotient += multiple
print(quotient)
print(dividend)