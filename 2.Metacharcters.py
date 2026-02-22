import re

txt="the 1 rain in  78 spain 5"

x=re.findall("[a-h]",txt)#find all lower case charcters  between a and h
x1=re.findall("\d",txt)#find all digit characters
x2=re.findall("s...n",txt)#search for a sequence that start with s ,followed by three characters,and an n
x3=re.findall("^the",txt)#check if the string starts with 'the'

if x3:
    print("yes,the string starts with 'the'")
else:
    print("no match")

x4=re.findall("5$",txt)#check if the string ends with 5

if x4:
    print("yes,the string ends with 5")
else:
    print("no match")

x5=re.findall("s.*n",txt)#that use for 0 or more characters
x6=re.findall("s.+n",txt)#that use for 1 or more characters
x7=re.findall("t.?e",txt)#that use for 0 or 1 characters
x8=re.findall("s.{3}n",txt)#that use for specify the exact numbers
x9=re.findall("in|is",txt)

if x9:
    print("yes,there is at least one match")
else:
    print("no match")


print("find all lower case charcters  between a and h",x)
print("find all digit characters",x1)
print("search for a sequence that start with s ,followed by three characters,and an n",x2)
print("that use for 0 or more characters",x5)
print("that use for 1 or more characters",x6)
print("that use for 0 or 1 characters",x7)
print("that use for specify the exact numbers",x8)