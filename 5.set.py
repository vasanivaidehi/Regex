import re

txt="the 0 rain 1in spain56:11"

x=re.findall("[arn]",txt)#Check if the string has any a, r, or n characters:
print(x)

x1=re.findall("[a-n]",txt)#Check if the string has any characters between a and n:
print(x1)

x2= re.findall("[^arn]", txt)#Check if the string has other characters than a, r, or n:
print(x2)

x3= re.findall("[0123]", txt)#Check if the string has any 0, 1, 2, or 3 digits:
print(x3)

x4= re.findall("[0-9]", txt)#Check if the string has any digits:
print(x4)

x5= re.findall("[0-5][0-9]", txt)#Check if the string has any two-digit numbers, from 00 to 59:
print(x5)

x6= re.findall("[a-zA-Z]", txt)#Check if the string has any characters from a to z lower case, and A to Z upper case:
print(x6)

x7= re.findall("[+]", txt)#Check if the string has any + characters:
print(x7)