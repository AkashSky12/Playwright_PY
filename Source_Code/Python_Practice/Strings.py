str = "RahulShettyAcademy.com"
str1 = "Consulting firm"
str2 = "RahulShetty"

#Print using index
print(str[1])

#Print substring from given string
print(str[0:5])

#To concatenate 
print(str+str1)

#To check if str2 is present in str, if present prints true
print(str2 in str)

#Split string
var = str.split(".")
print(var)

#Trim is used to remove the wide spaces 
str3 = "   Akash    "
print(str3)
print(str3.strip())
#To trim only left/right side of the string
print(str3.lstrip())
print(str3.rstrip())