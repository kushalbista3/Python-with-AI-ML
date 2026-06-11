#making every word first letter capital
""" name="kushal bista is a gay"
new_name=name.title()
print(f"Original: '{name}'")
print(f"After title(): '{new_name}'") """
""" first_name="kushal"
last_name="bista"
full_name=first_name+" "+last_name
print(f"Full Name: {full_name}")
new_full_name=f"{first_name} {last_name}"
print(f"Full Name using f-string: {new_full_name}")
new_full_name2=new_full_name.split()    
print(f"Full Name split into list: {new_full_name2}")
print(f"first name in uppercase: {first_name.upper()} last name in lowercase: {last_name.lower()}") """

""" full_name="Kushal Bista"
first_name, last_name = full_name.split()
print(f"First Name: {first_name}")
print(f"Last Name: {last_name}")   """  

""" name="kushal#bista#is#a#gay"
new_name=name.split("#")
print(f"Name split into list: {new_name}")  
print(new_name[0]) """

""" 
#making first name letter capital and rest small
name="kushal bista is a gay"
new_name=name.capitalize()
print(f"Original: '{name}'")
print(f"After capitalize(): '{new_name}'") """

""" Task 1 
name="  ___ --firoj ##@@ karki 123 $$"
first_name= firoj
last_name= karki """
""" 
name="  ___ --firoj ##@@ karki 123 $$"
new_name=name.strip(" _-@#$123").replace("##@@","")
print(f"firstname: {new_name.split()[0]}")
print(f"lastname: {new_name.split()[1]}") """

""" Task 2
name=" __--$*) firoj ## @@ karki 123 @@()"
first_name= firoj
last_name= karki  """


""" name=" __--$*) firoj ## @@ karki 123 @@()"
final_name=name.strip(" @*_-$() 231 ").replace(" ## @@ "," ")
print(final_name)
first_name=final_name.capitalize().split()[0]
print(f"{first_name}")
last_name=final_name.split()[1].capitalize()
print(f"{last_name}") """


""" phn_1="(+977) 981110000"
phn_2=phn_1.replace("(+977) ","")
print(phn_2)
phn_3="+977"+phn_2
print(phn_3) """


text= " $$ Samip ** % (+977)9811000091"
full_detail=text.lstrip(" $$ ").replace(" ** % "," ")
first_name , phn_no=full_detail.split()
print(f"First name :{first_name}\nPhone number : {phn_no.replace("(+977)","")}")

