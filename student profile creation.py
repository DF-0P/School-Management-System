print('''student profile data collection and file creation progam for ST ANNE'S PRI & SEC SCH
made by Dominic Francis alias Kurai Umi
facebook contact : www.facebook.com/DF-0P'''.upper())

#the code bellow is to collect the dat from the students
sn = input("what is your reg number? (YEAR-SA-NUM): ")
name = input("what is your name?: ")
form = input("what is your class?: ")
DOB = input("what is your date of birth?: ")

#the code below is to print the data entered by the student to assure their entered data
print(f"""
your reg number is {sn}
your name is {name}
your class is {form}
your Date of Birth is {DOB}
""")

#list function made to enable data iteration entry possible
d = [sn, name, form, DOB]

#student file creation fucntion
# NOTE: please change the "h\\{sn}.txt" with the location of where you want to store that partiular SET's data
s = open(f"h\\{sn}.txt", "a+")
for i in d:
    f = s.write(f"\n{i}")
