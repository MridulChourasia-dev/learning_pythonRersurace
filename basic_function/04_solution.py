# Create a function that return both the area and circumfrance of the circle 
# givn radius,

import math
def circle_stats(radius):
    area =  math.pi * radius ** 2
    circumfrarance = 2 * math.pi * radius
    return area, circumfrarance

a, c = circle_stats(3)
print("Area: ", a, "Cricumferrance", c)
#  assigement: how can i precise the value of variable





