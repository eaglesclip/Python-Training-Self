'''
A convertoer to convert temp from Celcius to Fahrenheit
'''

temp =input ('Enter the temp in celcius: ')
temp = float (temp)

temp_f = (temp * 9/5) + 32
temp_f = str(temp_f)

print ('Temp converted to fahrenheit:\t' + temp_f)




