import pickle
class Stud:
    def __init__(self, id, name, marks):
        self.id = id
        self.name = name
        self.marks = marks
        
    def __str__(self):
        return f"Id:{self.id}, Name:{self.name}, Marks:{self.marks}"
           
li = []
while True:
    try:
        id = int(input("Enter ID : "))
        name = input("Enter Name : ")
        marks = int(input("Enter Marks : "))
    except ValueError as e:
        print("Value Error : ",e)
    else:
        s = Stud(id, name, marks)
        li.append(s)
        
    ch = input("Do you want to continue (Y/N) : ")
    if ch=='N' or ch=="n":
        break

for i in range(1, len(li)):
    for j in range(0, len(li)-i):
        if li[j].marks > li[j+1].marks:
            li[j],li[j+1] = li[j+1], li[j]
            
try:
    with open("student.dat", "wb+") as f:
        pickle.dump(li, f)
        f.seek(0)  
        data = pickle.load(f)

except Exception as e:
    print("Error:", e)
    
else:
    print("\nStudent Records from File:")
    for i in data:
        print(i) 
