# display your name 5 times using loops

numbers=[1,2,3,4,5]
for i in numbers:
    print('Judy')
#print your name 100 times  

nums=list(range(1,101)) 

for num in nums:
    print('judy')

#display even number btn 1 and 50

my_list=list(range(1,51))

for i in  my_list:
    if i%2==0:
        print(i)

# display numbers divisble by 5 btn 100 and 200 using loops
numbs=list(range(100,201))

for i in numbs:
    if i%5==0:
        print(i)

#display numbers divisible by 5 and 7 btn 1 and 200 using loops

numbers=list(range(1,201))

for i in numbers:
    if i%5==0:
        print()
    
        if i%7==0:
            print(i)

numbs=list(range(100,201))
div=[]

for i in numbs:
    if i%5==0:
        div.append(i)
print(div)

numbers=list(range(1,201))
divisible=[]

for i in numbers:
    if i%5==0 and i%7==0:
        divisible.append(i)
print(divisible)

my_lst=list(range(1,4))
attempts=3
for i in my_lst:
    pin=input('Enter your pin:')
    correct_pin='2434'
    if pin==correct_pin:
        print('Access granted')
        break
    else:
        remaining_att=attempts-i
        if remaining_att>0:
            print(f'wrong pin try again{remaining_att} attempts remaining')
        else:
            print('Account blocked')
    
        





