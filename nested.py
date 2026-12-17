age=input('Enter your age')
age=int(age)
if age>18:
    license==input('Do you have your drivers license:yes/no:')
    if license=='yes':
        print('you are eligible to drive')
    else:
        print('you are too eligible to drive')
else:
    print('you are too young to drive')

credit_score=int(input('enter your credit score'))
annual_income=float(input('enter your annual income'))
if credit_score> 700:
    if annual_income> 50000:
        print('loan approved')
    else:
        print('income requirement not met')
else:
    print('credit score too low')


