'''
Minilab for converting temp from fahrenheiot to celcius
'''


temp = input ('Enter temp in fahrenheit: ' )

temp  = float(temp)

temp_c = ((temp -32) *5/9)
temp_c=str(temp_c)
print ('Temperature in celcius: \t' + temp_c)




