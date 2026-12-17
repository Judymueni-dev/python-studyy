valid_ids=[101, 102, 103]
user_id=105
#print access granted "if user_id is in valid_ids"'print access denied if user_id is not in valid_ids

if user_id in valid_ids:
    print('Access granted')
else:
    print('Access denied')

x="Judy"
print(type(x))

if type(x)==str:
    print('string detected')
elif type(x)==int:
    print('integer detected')
else:
    print('unknown type')

x=7
y=14

if x % 2==0:
    if x % 2 ==0:
        print('x and y are both even')
    else:
        print('only x is even')
else:
    if y % 2==0:
        print('only y is even')
    else:
        print('Neither x nor y are even')
