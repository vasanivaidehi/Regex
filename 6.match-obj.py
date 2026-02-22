import re

#Search for an upper case "S" character 
# in the beginning of a word, and print its position:

txt = "The rain in Spain"
x = re.search(r"\bS\w+", txt)
print(x.span())

#The string property returns the search string:

txt = "The rain in Spain"
x1= re.search(r"\bS\w+", txt)
print(x1.string)

txt = "The rain in Spain"
x2= re.search(r"\bS\w+", txt)
print(x2.group())
