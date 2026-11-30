# Creating age checker
## Senior 65+, ## Adult 18-64, ## Teen 13-17, ## Child 5-12, Infant 0-4, ## Invalid age <0
###
age = 45
age =int(age)
if age >= 65:
    print ('Senior')
else:
    if age >= 18 and age < 65:
        age_text = 'Adult'

        if age < 18 and age >= 13:
            age_text = 'Teen'   
            if age >5 and age < 13:
                age_text = 'child'
            else:
                if age >= 0 and age <= 4:
                    age_text = 'Infant'
                else:
                    age_text = 'Invalid age'

print ('Age is : ' + str(age) + ' and age group is : ' + age_text)
###


