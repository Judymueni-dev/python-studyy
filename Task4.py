#numbers = (10, 20, 30, 40, 50)Add 60 to the end,Replace 30 with 35.

numbers = (10, 20, 30, 40, 50)
numbers=list(numbers)
print(type(numbers))
numbers.append(60)
print(numbers)
numbers[2]='35'
print(numbers)

numbers=tuple(numbers)

 #values = (15, 5, 30, 25, 10) arrange the elements in ascending order.
values = (15, 5, 30, 25, 10)
values=sorted(values)
print(values)
fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
#Count occurrences of "banana",Remove all occurrences of "banana".
print(fruits.count("banana"))

names = ("Alice", "Bob", "Charlie", "David")

#Reverse the order of elements using sort method.
names=list(names)
names=sorted(names,reverse=True)
print(names)
names=tuple(names)

colors = ("red", "blue", "green")
#add "yellow" at index 1,Extend with ["purple", "orange"]
colors=list(colors)
colors.insert(2,"yellow")
print(colors)
colors.extend(["purple","orange"])
print(colors)
colors=tuple(colors)
print(type(colors))



