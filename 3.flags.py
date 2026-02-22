import re

txt="vaidehi"
txt1="""hi
my 
name
is
a vaidehi"""
txt2="the rain in spain falls mainly on the plain"

print(re.findall("\w",txt,re.A))#find all ASCII matches

#Search for a sequence that starts with "my", 
# followed by one character, even a newline character,
#  and continues with "is":
print(re.findall("my.*is",txt1,re.S))#DOTALL
print(re.findall("name",txt1,re.I))#IGNORECASE case uinsensitive match
print(re.findall("^a",txt1,re.M))#MULTILINE Search for the sequence "a", at the beginning of a line:
print(re.findall('\w',txt1,re.U))#UNICODE find all unicode matches


pattern="""
[A-Za-z]* #starts with any letter
ain+      #contains 'ain'
[a-z]*    #followed by any small letter
"""

print(re.findall(pattern,txt2,re.X))#VERBOSE Find and return words that contains the phrase "ain"