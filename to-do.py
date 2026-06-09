from datetime import datetime

class to_do_list:
    def __init__(self):
        self.tasks=[]
    def menu(self):
        while True:
            print('''
            PRESS 1:ADD TASK
            PRESS 2:VIEW TASK
            PRESS 3:DELETE TASK
            PRESS 4:SEARCH TASK
            PRESS 5:EXIT
                  ''')
            choice=int(input("ENTER YOUR CHOICE="))
            if choice==1:
                self.add_task()
            elif choice==2:
                self.view_task()
            elif choice==3:
                self.dlt_task()
            elif choice==4:
                self.search_task()
            else:
                print("THANK YOU!")
                break
    def add_task(self):
        task=input("ENTER YOUR TASK=")
        date=input("ENTER DATE OF TASK (dd-mm-yyyy)=")
        with open("demo.txt","a") as file:
                file.write(f"{date}|{task}\n")
                print("TASK ADD SUCCESSFULLY")

    def view_task(self):
        with open ("demo.txt","r") as file:
            data=file.read()
            if data!='':
                print(data)
            else:
                print("there are no data in file")
    def dlt_task(self):
        dlt_task=input("enter task name to delete:")
        with open ("demo.txt","r") as file:
            data=file.readlines()
        with open("demo.txt","w") as file:
            found=True
            for line in data:
                date,task_name=line.strip().split("|")
                if task_name.lower()!=dlt_task.lower():
                    file.write(line)
                else:
                    found=True
            if found:
                print("task deleted")
            else:
                print("task not found")
    def search_task(self):
        name=input("ENTER TASK NAME TO SEARCH IN FILE:")
        with open ("demo.txt","r") as file:
            data=file.read()
            if name in data:
                print("data found",data)
            else:
                print("data not found")
         
        
t1=to_do_list()
t1.menu()