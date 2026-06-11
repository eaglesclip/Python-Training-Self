# Self attempt calc lab

# these 2 lines for defining user input. Note num1 and 2 are strings
num1 = input('Enter 1st number: ')
num2 = input('Enter 2nd number: ')

# Convert num1 and 2 to float (because input is numbers or fraction)

num1 = float(num1)
num2 = float(num2)

#Following actions will be done for the above. Note add is a float. 

add = num1+num2
subtract = num1 - num2
multiply = num1 * num2
divide = num1 / num2

# convert to strings

add = str(add)
subtract = str(subtract)
divide = str(divide)
multiply = str(multiply)

print ('Addition: ' +add + '\nSubtraction: ' +subtract+ '\nMultiply: ' +multiply+ '\nDivide ' +divide)












