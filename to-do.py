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
            if choice ==1:
                pass
            elif choice==2:
                pass
            elif choice==3:
                pass
            elif choice==4:
                pass
            elif choice==5:
                print("THANK YOU!")
                break
            else:
                print("thn")
        

t1=to_do_list()
t1.menu()