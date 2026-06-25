#string methods 
#strings are immutable these function just return new strings
str="Ardon"
#upper() and lower()
print(str.upper())
print(str.lower())

#strip()- removes any leading or forward white spaces

str2="     hello    "
print(str2.strip())


#rstrip()- removes any trailing characters
str3="ardon!!!"
print(str3.rstrip("!"))

#replace()- replaces characters all occurences
print(str3.replace("ardon","hello"))
print(str3.replace("a","s"))

#capitalize()- makes the first letter capital and all other small
str4="intRODuction tO js"
print(str4.capitalize())


#center()- adds spaces or any character before and after the string to match the total length given as the parameter
str5="ardon"
print(str5.center(20,"."))
print(str5.center(20))


#count() - counts the number of occurence of a character or a string 
str6="adrthafjafjaaa"
print(str6.count("a"))


#startswith() and endswith()
str7="denver"
print(str7.startswith("d"))
print(str7.endswith("r"))

#find() and index() - both return the index of the occurence but difference is that find returns -1 if not found and index raises an exception error
print(str7.find("v"))



#isalnum()- return True if the string contains A-Z,a-z,0-9, false if any punctuation marks or anything
str8="WelCOMEtothecONSO77LE"
print(str8.isalnum())

#isalpha()-returns True if the string contains A-Z,a-z else false for anything else
print(str8.isalpha())

#islower() isupper()- all characters are lower or upper

#isspace()- true if all characters are space
str9="    "
print(str9.isspace())

#isprintable()- if all characters are printable there shouldnt be an escape sequence \n \t
str10="printable"
print(str10.isprintable())

#istitle()- return true if the first character of every word in a string is uppercase

#swapcase()- swaps the cases
str11="weLcomE"
print(str11.swapcase())

