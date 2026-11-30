## Build a simple grocery ist using lists
## Ask user for the items and add to lists
## Do not add duplicates



grocery_list = []
while True:
        print()

        new_item = input("Enter an item for your grocery list: (Type Q to Quit): ")
                        
        if new_item == "Q":
         break
        if grocery_list.count(new_item)>0:
             print ('item already in list') 
             continue
        grocery_list.append(new_item)
for i in range(len(grocery_list)):
     print(i+1, '.' , grocery_list[i])

print()

print(grocery_list)


