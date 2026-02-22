import re

txt="the rain in spain"

x=re.findall("in",txt)#print list of all matches
x1=re.search("\s",txt)#search for white space charcter in string
x2=re.split("\s",txt,1)#split the list with one occureness
x3=re.sub("\s"," hii ",txt,2)#replace white space with count 1

print(x)
print(x1)
print(x2)
print(x3)