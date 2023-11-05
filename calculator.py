firstNumber=int(input("Enter your first number : "))
Function=str(input("Enter the sum ( +,/,*,-) : "))
secondNumber=int(input("Enter your Second number : "))

if Function=='+':
    output=firstNumber+secondNumber
elif Function == '/':
    output=firstNumber/secondNumber
elif Function == '*':
    output=firstNumber*secondNumber
elif Function == '-':
    output=firstNumber-secondNumber

print("Answer is: ",output)