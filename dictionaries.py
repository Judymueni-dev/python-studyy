person={'name':'Alex',
        'Id':45678536,
        'age':22,
        'city':'Kisumu'
        

}
print(person)
print(type(person))
print(person['name'])
print(person['age']),

person['state']='Kenya'
print(person)

person['age']=40
print(person)
person['occupation']='Lawyer'
print(person)
person['name']='Judy'
print(person)

print(person.keys())
print(person.values())
print(person.items())
print(person.get('age'))
person.clear()
print(person)