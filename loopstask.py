nums=list(range(1,51))
div=[]
for i in nums:
    if i%7==0 or i%5==0:
        div.append(i)
print(div)

sum=0
lst=list(range(10,41))

for i in lst:
    sum +=i
    average=sum/31

print('sum',sum)
print('average',average)

numbers=list(range(10,51))
odd=[]

for i in numbers:
    if i%5==0:
        odd.append(i)
        if len(odd) ==10:
            break
print(odd)


numb=int(input('enter number'))
multiples=list(range(1,11))

for i in multiples:
    print(f'{numb}*{i}={numb*1}')

my_list=list(range(1,51))
even=0

for i in my_list:
    if i%2==0:
        even+=1
print(even)


ls1= [('Jay','20'), ('Mo','30'), ('Mya','32')]

total=0
for i in ls1:
    total+=int(i[1])
print(total)








password=list(range(1,4))
attempts=4
for i in password:
    password=input('Enter your password:')
    correct_password='admin@123'
    if password==correct_password:
        print('Access is granted')
        break
    else:
        remaining_att=attempts-i
        if remaining_att>0:
            print(f'wrong pin try again{remaining_att} attempts remaining')
        else:
            print('Account blocked')
    
        

