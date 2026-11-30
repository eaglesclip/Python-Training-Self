## Age based price calculator
## <8: 50% discount, 8-14: 40% discount, 15-64: no discount, 65+: 30% discount

age = int(input('Enter your age: '))
ticket_price = 40


if age < 18  : 
     discount = 0.5*ticket_price
     ticket_price-=discount

     if age >14:
      discount = 0.4*ticket_price
      ticket_price-=discount
    
     elif age > 8:
      discount = 0.4*ticket_price
      ticket_price-=discount

     else:  
      discount = 0*ticket_price
      ticket_price-=discount
else:
    if age >= 65:
        discount = 0.3*ticket_price
        ticket_price-=discount
   

print ('Your age is : ' ,age, '\n Your price is : ' ,ticket_price)
   

