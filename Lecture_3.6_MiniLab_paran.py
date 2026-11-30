'''
Mini Lab for understanding percedence in operators - logical
'''

hot = True
sunny = False
weekend = True
sunday = True
saturday = False


print (hot and sunny)  # Fasle
print(hot or sunny)    # True
print (not hot or (sunny and weekend))  # False
print (hot and (weekend and not sunny))  # True
print (sunday and (weekend and hot))  # True
print (hot and (saturday or hot) and (weekend and hot))  # True
