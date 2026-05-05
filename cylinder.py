import math
def surf_area(r,h):
    surf_area=2*math.pi*r**2+2*math.pi*r*h
    return surf_area

def volume(r,h):
    volume=math.pi*r**2*h
    return volume

radius=int(input("Enter radius="))
height=int(input("Enter height="))
print("Surface area=",surf_area(radius,height))
print("Volume=",volume(radius,height))
