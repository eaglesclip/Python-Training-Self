#Countdown timer using while loop and time package

import time
counter = 10


while counter >= 0:
    pass
    print('Countdown : ' , counter)
    time.sleep(1)
    counter -= 1

for i in range(1,10,2):
    print('Sequence : ' , i)  
    print('Countdown square : ' , i**2)

for i in range(4):
    print('Hello DOMER', i, '\n i counter: ' , i)


for i in range(1, 10):
     if i==5:
            print('i is 5, breaking the loop')
            break
print ('code ended')
