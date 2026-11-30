'''

just to test print statements

'''

'''

number = input ('Enter number in c:' )
number = float (number) 

temp_f = (number -32) *5/9
temp_f = str(temp_f)

print ('Temperature in f : \t' + temp_f)
      
'''

'''
temp = input ('input celcius: ')
temp = float (temp)

temp_f = ((temp * 9/5) + 32)
temp_f = str(temp_f)
print ('temperature in Fahren : \t' + temp_f)

###
'''
'''
temp = input ('Enter number in Celcius: ')
temp = float(temp)

temp_f = (temp*9/5) +32

temp_f = str(temp_f)

#print('Temp in Fahrenheit is : \t' + temp_f  + ' deg fahrenheit')
print('Temp in Fahrenheit is : \n' + temp_f  + ' deg fahrenheit')
'''


'''
marks = input('Enter your marks : ')
marks = float (marks)

if marks >= 95:
    grade = 'A+'

elif marks >= 90:
    grade = 'A'

elif marks >= 80:
    grade = 'B'

elif marks >= 70:
    grade = 'C'

elif marks >= 60:
    grade = 'D'

elif marks >= 55:
    grade = 'E'

else:
    grade = 'f'

print('your marks are : ' ,marks, '\nYour grade : ' +grade)
'''    

'''

weather = 'rainy'
temp = 37

if weather != 'sunny':
    if temp >=30 and temp <36:
        print('weather will be very hot')
    elif temp > 35 :
            print('weather will be extremely hot')
    else:
            print('weather is pleasant')
else:
    print('It is raining, dont go out')

    print ('Code Dumeel')

'''



age = int(input('Enter your age: '))

if age >= 65:   
    age_text = 'Senior'
elif age >= 18 and age < 65:
    age_text = 'Adult'  
elif age < 18 and age >= 13:
        age_text = 'Teen'
elif age >5 and age < 13:
        age_text = 'child'
elif age >= 0 and age <= 4:
        age_text = 'Infant'
elif age <=0:  
            age_text = 'Invalid age'      
else: 
    age_text = 'Invalid age'

print('Your Age is : ' ,age, '\nYour aAge group is : ' +age_text)    



