## Create a function to define area of a circlefrom radius
## Area = π * r^2 Pi (3.14) and r is radius of circle

# def area_of_circle(r):
#     pi = 3.14
#     area = pi * (r ** 2)
#     return area
# radius = float(input("Enter the radius of the circle: "))
# calc_area = area_of_circle(radius)
# print('Area of circle with radius', radius, 'is:', calc_area)

def usd_inr():
    usd = float(input("Enter the amount in USD: "))
    inr = usd * 95.7
    return inr

converted_amount = usd_inr()
print('Amount in INR:', converted_amount)
