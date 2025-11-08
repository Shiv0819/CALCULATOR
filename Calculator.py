print('*********CALCULATOR*********')

def add(number1,number2):
    return (number1+number2)

def subtract(number1,number2):
    return (number1-number2)

def multiply(number1,number2):
    return (number1*number2)

def division(number1, number2):
    try:
        if number2 == 0:
            return 'Cannot divide by zero. Please enter a different number for number2.'
        return number1 / number2
    except Exception as e:
        return f"An error occurred: {e}"

def avg(number1,number2):
    return (number1+number2)/2

def modulus(number1,number2):
    return (number1%number2)

def floating(number1,number2):
    return (number1//number2)

while True:
    print('\ncalculation of different operation \n1.ADDITION \n2.SUBTRACT \n3.MULTIPLY \n4.DIVISION \n5.AVG \n6.MODULUS \n7.FLOATING\n')
    select = int(input('Select the operation number which you want to use: \n->[1,2,3,4,5,6,7]\n'))
    number1 = int(input('Enter the 1st number: '))
    number2 = int(input('Enter the 2nd number: '))
    
    if select == 1:
        print(f'The addition of 2 numbers {number1} + {number2} = {add(number1, number2)}')
    elif select == 2:
        print(f'The subtract of 2 numbers {number1} - {number2} = {subtract(number1, number2)}')
    elif select == 3:
        print(f'The multiply of 2 numbers {number1} * {number2} = {multiply(number1, number2)}')
    elif select == 4:
        print(f'The division of 2 numbers {number1} / {number2} = {division(number1, number2)}')
    elif select == 5:
        print(f'The average of 2 numbers ({number1} + {number2}) / 2 = {avg(number1, number2)}')
    elif select == 6:
        print(f'The modulus of 2 numbers {number1} % {number2} = {modulus(number1, number2)}')
    elif select == 7:
        print(f'The floating division of 2 numbers {number1} // {number2} = {floating(number1, number2)}')
    else:
        print('Invalid number: please enter a number shown in the operation selection.')

    repeat = input('Do you want to perform another calculation? (y/n): ')
    if repeat != 'y':
        print('Thank you for using the calculator. Goodbye!')
        break