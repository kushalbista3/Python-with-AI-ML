#Data Cleaning Functions in Python

""" lstrip() l means left strip
rstrip() r means right strip
strip() 
replace() """
# lstrip() removes leading whitespace characters from a string.
# rstrip() removes trailing whitespace characters from a string.
# strip() removes both leading and trailing whitespace characters from a string.  
# replace() replaces occurrences of a specified substring with another substring in a string.


#name="--- My sister's name is Alex ---  123 3 4 _ "-> present data
""" name ="    Kushal"
new_name = name.lstrip()
print(f"Original: '{name}'")
print(f"After lstrip(): '{new_name}'") """

""" name= "Alex        "
new_name = name.rstrip()
print(f"Original: '{name}'")
print(f"After rstrip(): '{new_name}'") """

""" name = "   Alex   "
new_name = name.strip()
print(f"Original: '{name}'")
print(f"After strip(): '{new_name}'")
another_name = name.lstrip().rstrip()   
print(another_name) """
""" firstname="Kushal Shrestha"
new_name=firstname.replace("Shrestha","Bista")
print(f"Original: '{firstname}'")
print(f"After replace(): '{new_name}'")

number= "123 333 334"
new_number=number.replace(" ","")
print(f"Original: '{number}'")
print(f"After replace(): '{new_number}'") """

""" name="kushal33"
new_name=name.rstrip("33")
print(f"Original: '{name}'")
print(f"After rstrip('33'): '{new_name}'") """

""" name="33kushal33"
new_name=name.strip("33")
print(f"Original: '{name}'")
print(f"After strip('33'): '{new_name}'")
nam="--samridha__"
new_nam=nam.strip("-_")
print(f"Original: '{nam}'")
print(f"After strip('-_'): '{new_nam}'") """


""" name = "12Kushal2"
new_name = name.strip("21")
print(f"Original: '{name}'")
print(f"After strip('21'): '{new_name}'") """


""" 
name="    --- My sister's name ---- is Alex ---  123 3 4 _ "
new_name = name.strip(" - _12334").replace("----","")
print(f"Original: '{name}'")
print(f"After strip('- _12334'): '{new_name}'") """ 




