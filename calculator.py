import math

print('==================')
print('Area Calculator 📐')
print('==================')
print('1) Triangle')
print('2) Rectangle')
print('3) Square')
print('4) Circle')
print('5) Quit')

number=int(input('Which shape: '))

if number == 1 :
    s = int(input('Side: '))
    area = s**2
    print(f'The area is {area}')

elif number==2:
    l = int(input('Length: '))
    w = int(input('Width: '))
    area= l * w
    print(f'The area is {area}')

elif number == 3:
    h = int(input('Height: '))
    b = int(input('Base: '))
    area = int((h * b)/2)
    print(f'The area is {area}')

elif number == 4:
    r=int(input('Radius: '))
    area=int(pi*(r**2))
    print(f'The area is {area}')

else:
    print('Quit')
