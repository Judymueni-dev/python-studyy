#given two strings str1 and str2 , write a conditional statement that checks:
#if str1 is longer than str2, print str1 islonger
#if str2 is longer than str1, print str2 is longer
#qif both have equal length, print both are of equal length

str1="bag"
str2="calculator"
if len(str1)>len(str2):
    print('str1 is longer')
elif len(str2)>len(str1):
    print('str2 is longer')
else:
    print('both are of equal length')