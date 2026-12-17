# Take three inputs from a user, separately .print the largest of numbers
num1=int(input('first number'))
num2=int(input('second number'))
num3=int(input('thiird number'))

if num1>=num2 and num1>=num3:
    print(num1,'is the largest')
elif num2>=num1 and num2>=3:
    print(num2,'is the largest')
else:print(num3,'is the largest')

temp=int(input('temp'))

if temp>30:
    print('temp too high')
elif temp>15:
    print('normal temp')
else:
    print('cold temp')

x=18
y=120

if x>=10 and x<=20 and y>100:
    print('conditions met')
else:
    print('conditions not met')

password='secret1234'
correct_password="secret123"

if correct_password=='password':
    print('Access granted')
else:
    print('Access denied')

student_score=int(input('enter student score'))
attendance_score=int(input('enter attendance score'))
if student_score>=90:
    if attendance_score>80:
        print('excellent student')
    else:
        print('goodscore')
else:
    print('good score, but attendance needs improvement')



 