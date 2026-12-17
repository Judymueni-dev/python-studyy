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

start_date='2024-01-01'
end_date='2024-12-31'

if start_date<end_date:
    print('invalid period')
elif start_date>end_date:
    print('invalid period')
else:
    print('one-day period')