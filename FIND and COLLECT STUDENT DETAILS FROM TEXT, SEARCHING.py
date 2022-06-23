print('''Find student spec info in their data file progam for ST ANNE'S PRI & SEC SCH
made by Dominic Francis alias Kurai Umi
facebook contact : www.facebook.com/DF-0P'''.upper())
#collect reg_num from student
try:
    reg_num = input("what is your reg number?(YEAR-SA-NUM): ")
    #use reg number to open the file
    open_file = open(f"h\\{reg_num}.txt", "r+")
    #the code below to read the lines
    b = open_file.readlines()
    #what to find in the student data file
    c = input("what do you want to search in file?: ")
    #variable below to get location of the search keyword
    place = 0
    #for loop to search for keyword in text lines
    for i in b:
        #for loop to search in text inline spliit() function list
        for f in i.split():
            #if condition to find serch keyword in inline
            if c in f.lower():
                print("yes")
                place +=1
                print(f"located at line {place}")
                print(f"{i}")
                break
        place += 1
except:
    print(f"no directory with {reg_num}")