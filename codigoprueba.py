
#Student Dictionary

students = { 
    1: { 
        
        "student_id": 1140894588,
        "name": "Eymi",
        "last_name": "Quintero",
        "age": 28,
        "program": "software development and programming",
        "status": "active",

    }, 

    2: {
         "student_id": 1143154454, 
        "name": "Janier",
        "last_name": "Teheran",
        "age": 30,
        "program": "software development and programming",
        "status": "inactive"


    }
} 

#function to view list of students

def show_students ():
    print("\nstudents list: ")
    for key, student in students.items():
        print(key, student)

#function to add a student

def add_students (): 
    key = len(students) +1
    name = input("please enter a name: ")
    last_name = input("please enter last name: ")
    age = int(input("enter age: "))
    student_id = int(input("enter id: "))
    program = input("enter a program: ")
    status = input("enter a status: ")

    students[key] = {
        "student_id" : student_id,
        "name": name,
        "last name" : last_name,
        "age" : age,
        "program" : program,
        "status" : status
    }

    print("Student add correct")

#function to search by ID

def search_for_id():
    search_id = int(input("Enter the ID to search: "))
    found = None

    for student in students.values():
        if student["student_id"] == search_id:
            found = student

    if found:
        print("found:", found)
    else: 
        print("not found")

def delete_students():
    students = students
    del students ["2"]

# program menu

while True: 
    
    print("\n------ LIST OF STUDENTS---------")
    print("\n---- Menu----")
    print("1. view student")
    print("2. add student")
    print("3. search student for id")
    print("4. delete students")
    print("5. exit")
    
    option = input("Choose a option: ")

    if option == "1":
        show_students()

    elif option == "2":
        add_students()

    elif option == "3":
        search_for_id()

    elif option == "4":
        delete_students

    elif option == "5":
        print("exit")
        break

    else:
        print("Opción inválida")

    # continue the program 
    continuar = input("\n¿Deseas hacer otra acción? (s/n): ")
    if continuar.lower() != "s":
        print("Programa finalizado")
        break