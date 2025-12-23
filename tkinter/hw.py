from tkinter import *
# root=Tk()
# root.geometry("500x400")
# var=Label(text="ready!!",bg="black",fg="red",padx=500,pady=10)
# var.pack(side=BOTTOM)
# root.mainloop()

#*************************************************
# from tkinter import *

# root=Tk()
# root.geometry("655x343")
# f1=Frame(root,bg="grey",borderwidth=6)
# f1.pack(side=LEFT,anchor='nw')

# def start():
#     print("Press each button for info")
# def name():
#     print("Harry Bhai")
# def age():
#     print("28")
# def carrer():
#     print("Teacher")
# b1=Button(f1,text="Start",fg="red",command=start)
# b1.pack(side=LEFT,anchor='nw')
# b1=Button(f1,text="Name",fg="red",command=name)
# b1.pack(side=LEFT,anchor='nw' )
# b1=Button(f1,text="Age",fg="red",command=age)
# b1.pack(side=LEFT,anchor='nw')
# b1=Button(f1,text="Carrer",fg="red",command=carrer)
# b1.pack(side=LEFT,anchor='nw')

# root.mainloop()

#****************************************************

# import tkinter.messagebox as tsmg

# root=Tk()
# root.geometry("655x343")
# root.title("Gym Form")

# texts=[]
# def getval():
#    texts.append(nameValue.get())
#    texts.append(ageValue.get())
#    texts.append(noValue.get())
#    texts.append(wtValue.get())
#    f=open("hello.txt",'w')
#    for text in texts:
#       f.write(text+'\n')
#    f.close()

# def showmessage():
#    tsmg.showinfo("Message","You have been succesfully registered")


# info1=Label(text="Be-Fit! GYM Membership",fg="red",font="Helvetica 20 bold")
# info2=Label(text="Start you Fitness Journey with us")
# info3=Label(text="Fill out the Below Form*")
# info1.pack(side=TOP)
# info2.pack(side=TOP)
# info3.pack()



# f1=Frame(root,bg="grey",borderwidth=6,relief=SUNKEN)
# f1.pack(fill="x")

# name=Label(f1,text="Name",bg="grey",font="Comicsans 10 bold",pady=20)
# age=Label(f1,text="Age",bg="grey",font="Comicsans 10 bold",pady=20)
# no=Label(f1,text="Phone Number",bg="grey",font="Comicsans 10 bold",pady=20)
# wt=Label(f1,text="Weight",bg="grey",font="Comicsans 10 bold",pady=20)
# name.grid()
# age.grid(row=1)
# no.grid(row=2)
# wt.grid(row=3)

# nameValue=StringVar()
# ageValue=StringVar()
# noValue=StringVar()
# wtValue=StringVar()

# nameEntry=Entry(f1,textvariable=nameValue)
# ageEntry=Entry(f1,textvariable=ageValue)
# noEntry=Entry(f1,textvariable=noValue)
# wtEntry=Entry(f1,textvariable=wtValue)

# nameEntry.grid(row=0,column=1)
# ageEntry.grid(row=1,column=1)
# noEntry.grid(row=2,column=1)
# wtEntry.grid(row=3,column=1)

# Button(f1,text="Submit",command=lambda:[getval(),showmessage()]).grid()
# root.mainloop()

#****************************************************************

# root=Tk()
# root.geometry("455x233")
# root.title("Scrollbar tutorial")


# scrollbar=Scrollbar(root)
# scrollbar.pack(side=RIGHT,fill=Y)
# lbx=Listbox(root,yscrollcommand=scrollbar.set)
# lbx.pack(fill=BOTH)
# lbx.insert(END,"Heloo")
# scrollbar.config(command=lbx.yview)

# root.mainloop()
#************************************************************

class GUI(Tk):
    def __init__(self):
        super().__init__()
        self.geometry("744x388")
        

    def add(self):
        global i
        self.lbx.insert(ACTIVE,f"{i}")
        i+=1
    def createlistbox(self):
        self.lbx=Listbox(self)
        self.lbx.pack()
        self.lbx.insert(END,"End")
        Button(text="ADD",command=self.add).pack()
        self.scroll()

    # def scroll(self):
    #     self.scrlbar=Scrollbar(self)
    #     self.scrlbar.pack()
        
    #     self.lbx=Listbox(self,yscrollcommand=self.scrlbar.set)
    #     self.scrlbar.config(command=self.lbx.yview)
        
if __name__=="__main__":
    window=GUI()
    i=0
    window.createlistbox()
    # window.scroll()
    window.mainloop()