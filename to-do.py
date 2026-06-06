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
        date=input("enter date (dd-mm-yyyy)=")
        task_date=datetime.strptime(date,"%d-%m-%Y")
        task=input("ENTER YOUR TASK=")
        details=(task,task_date.strftime("%d-%m-%Y"))
        self.tasks.append(details)
        print(self.tasks)
    
    def view_task(self):
        for i in self.tasks:
            print("YOUR TASKS=",self.tasks)

    def dlt_task(self):
        task1=input("ENTER YOUR TASK NAME TO DELETE=")
        for i in self.tasks:
            if i[0]==task1:
                self.tasks.remove(i)
                print("task deleted",i)
        print("your lefts task:",self.tasks)
    
    def search_task(self):
        task2=input("ENTER YOUR TASK NAME TO SEARCH:")  
        for i in self.tasks:
            if i[0]==task2:
                print("TASK NAME:",i[0])
                print("TASK DATE",i[1])
            else:
                print("AWW! AS PER YOUR TASK THERE ARE NO ONE TASK AVAILABLE IN LIST")
        

        
t1=to_do_list()
t1.menu()