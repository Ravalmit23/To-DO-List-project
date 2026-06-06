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
            PRESS 5:EXI
                  ''')
            choice=int(input("ENTER YOUR CHOICE="))
            if choice==1:
                self.add_task()
            elif choice==2:
                self.dlt_task()
            elif choice==3:
                pass
            elif choice==4:
                pass
            else:
                print("THANK YOU!")
                break
    def add_task(self):
        date=input("enter date (dd-mm-yyyy)=")
        task_date=datetime.strptime(date,"%d-%m-%Y")
        task=input("ENTER YOUR TASK=")
        details=(task,task_date.strftime("%d-%m-%Y"))
        self.tasks.append(details)
        print(self.tasks)

    def dlt_task(self):
        task1=input("ENTER YOUR TASK NAME TO DELETE=")
        for i in self.tasks:
            if i in self.tasks:
                self.tasks.remove(i)
                print("task deleted",i)
        print("your lefts task:",self.tasks)
        

        
t1=to_do_list()
t1.menu()