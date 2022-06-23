'''a sequel to find and collect student detail from text, searching --- more refined'''



#get reg number as input  to open file
reg_num = input("what is your reg number?(YEAR-SA-NUM): ")
try:
    with open(f"h\\{reg_num}.txt", "r+") as a:
        print('''what do you want to get:
1. Name
2. Class
3. DOB''')
        #get user input for what data they need from the student data
        answer = input("answer: ")

    #data structure for class list default values... 
    #try first with list that try with tuple then with dictionaries, dont go with text yet
    #the index value in the data_structure should correspond with the index value in the student file
    #that way it is easy to get the value
        data_structure = ["space", "reg_number", "name", "class", "Date Of Birth"]


    #class attribute for student data
        class student_data:
            def __init__(self, space, name, age, form):
                self.space = space
                self.name = name
                self.age = age
                self.form = form


        #if statement for the answer of data search keyword
        if (answer == "1") or (answer == "2") or (answer == "3"):
            answer = int(answer) + 1
            
                #prints that the file is opened
            print("opened")
                #note in a list the order starts from 0
            print(f"{data_structure[answer]} is {a.readlines()[answer]}")
            a.close()
except:
    print(f"no directory with {reg_num}")