standard=int(input('enter standard amount'))
premium=int(input('enter premium amount'))
account_type=input('standard or premium')

if standard>500:
    if account_type=='standard':
        print('transaction exceeds the limit  for standard account')
    else:
        print('transaction approved')
elif account_type=='premium':
    if premium>1000:
        print('transaction approved')
else:
    print('wrong account type')