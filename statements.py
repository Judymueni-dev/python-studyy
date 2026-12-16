#if statement
if 20>50:

    print('20 is greater')
else:
     print('20 is less than')


age=5
if age>60:
    print('old')
elif age>25:
    print('adult')
elif age>14:
    print('teenager')
else:
    print('child')

temp=40
if temp>40:
    print('too hot')
elif temp>25:
    print('normal')
elif temp>15:
    print('warm')
else:
    print('cold temp') 

correct_password='admin12'
password='admin123'
if correct_password==password:
    print('access granted')
else:
    print('access denied')