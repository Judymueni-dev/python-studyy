text=" JOHn ."

#"john"
text1=text.strip(" .").lower()
print(text1)

#no 2
sentence_one= "The Dog Breed is German Shepherd" 
#only display Breed is German Shepherd

print(sentence_one[8:23])

sentence_two="Defeat for the Clinton forces, this was her moment of triumph"
# only display clinton forces

print(sentence_two[15:29])

#display length

sentence_four="The lazy dog; ran so fast; it hit the wall"
text=sentence_four.split(";")
print(len(text))

#4
first_name=" Joh.n"
last_name="Do,e"
#display John Doe
first_name=first_name.strip().replace(".","")
print(first_name)
last_name=last_name.replace(",", "")
print(last_name)
text5="john doe"
print(text5.title())

r='["E","W","C"]'
#display EWC
r=r.replace(",","")
r=r.replace("","")
r=r.replace("[","")
r=r.replace("]","")
print(r)