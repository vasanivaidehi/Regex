import re

txt="the rain 3 4 in 3 spain"

x=re.findall("\Athe",txt)#check if the string starts with the
print(x)

x1=re.findall(r"\bain",txt)#Check if "ain" is present at the beginning of a WORD:
print(x1)

x2=re.findall(r"ain\b",txt)#Check if "ain" is present at the end of a WORD:
print(x2)

x3=re.findall(r"\Bain",txt)#Check if "ain" is present at the end of a WORD:
print(x3)

x4=re.findall(r"ain\B",txt)#Check if "ain" is present at the beginning of a WORD:
print(x4)

x5=re.findall("\d",txt)#Check if the string contains any digits (numbers from 0-9):
print(x5)

x6=re.findall("\D",txt)#Return a match at every no-digit character:
print(x6)

x7=re.findall("\s",txt)#Return a match at every white-space character:
print(x7)

x8=re.findall("\S",txt)#Return a match at every NON white-space character:
print(x8)

x9=re.findall("\w",txt)#Return a match at every word character (characters from a to Z, digits from 0-9, and the underscore _ character)
print(x9)

x10=re.findall("\W",txt)#Return a match at every NON word character (characters NOT between a and Z. Like "!", "?" white-space etc.): 
print(x10)

x11=re.findall("spain\Z",txt)#Check if the string ends with "Spain":
print(x11)
