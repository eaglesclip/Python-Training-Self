'''
A py prog to apply all 6 arithmetic operations which are
Addition, Subtraction, Multiplication, Division,
Exponential and Modulus

'''

num1=input('Enter 1st number: ' )
num2=input('Enter 2nd number: ' )

# num1 and 2 are strings, change them to float or int for operation

num1 = float (num1)
num2 = float (num2)


# Apply operations
add = num1 + num2
sub = num1 - num2
mul = num1 * num2
div = num1 / num2
exp = num1 ** num2
mod = num1 % num2



# print the detail
print ('Input numbes are : ' , num1, num2)
print ('Addition Operation result : ' , add)
print('Subtraction operation result: ' , sub)
print ('multiplication op result : ' , mul)
print ('division operation result : ' , div)
print ('mod operation result : ' , mod)
print ( '**Expo operation result : ' , exp)





       




       
