fruits=('Apple','Pineapples','Guavas','Grapes','Banana')

print(fruits)
print(type(fruits))
print(fruits[3])
print(fruits[1:4])

#convert to list
fruits=list(fruits)
print(type(fruits))
fruits[4]='lemon'
print(fruits)
#convert to a tuple using the tuple
fruits=tuple(fruits)
print(type(fruits))
fruits=list(fruits)
fruits.append('watermelon')
print(fruits)

days = ("monday","tuesday","wednesday","thursday", "friday","saturday","sunday")


print(days[2])
print(len(days))
days=list(days)
days[3]='thur'
print(days)
days=tuple(days)
print(type(days))

