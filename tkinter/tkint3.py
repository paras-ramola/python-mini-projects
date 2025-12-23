from tkinter import*

#***********************************************************

# #Message Box

# import tkinter.messagebox as tsmg

# root=Tk()
# root.geometry("755x566")
# root.title("Pycharm GUI")

# def myfile():
#     print("FIle is Created")

# def help():
#     print("Help")
#     tsmg.showinfo("Help","For help visit the site www.tkinter.com")#iski return value: ok

# def rate():
#     print("rate us")
#     reply=tsmg.askquestion("Tell you experience","Was your experience good?")#iski return value :yes ,no
#     if reply =="yes":
#         msg="Rate us on PlayStore"
#     else:
#         msg="Tell us what went wrong.We will try to improve your Experience."
#     tsmg.showinfo("Feedback",msg)
# mainmenu=Menu(root)

# def updates():
#     ans=tsmg.askretrycancel("Support","Sorry!No updates available")
#     if ans:#if you press retry
#         updates()


# m1=Menu(mainmenu,tearoff=0)
# m1.add_command(label="New File",command=myfile)
# m1.add_command(label="New Text File",command=myfile)
# m1.add_command(label="Open File",command=myfile)
# m1.add_separator()#adds a line seprating the menu 
# m1.add_command(label="Help")

# root.config(menu=mainmenu)
# mainmenu.add_cascade(label="File",menu=m1)

# m2=Menu(mainmenu,tearoff=0)
# m2.add_command(label="Undo",command=myfile)
# m2.add_command(label="Redo",command=myfile)
# m2.add_separator()
# m2.add_command(label="Cut",command=myfile)
# m2.add_command(label="Paste")

# root.config(menu=mainmenu)
# mainmenu.add_cascade(label="Edit",menu=m2)

# m3=Menu(mainmenu,tearoff=0)
# m3.add_command(label="Help",command=help)
# m3.add_command(label="Rate",command=rate)
# m3.add_command(label="Updates",command=updates)

# mainmenu.add_cascade(label="Help",menu=m3)

# root.config(menu=mainmenu)

# root.mainloop()

#***************************************************************

#Sliders in tkinter

# import tkinter.messagebox as tsmg

# root=Tk()
# root.geometry("755x523")
# root.title("Slider Tutorial")

# def money():
#     print(f"Ruppes {myslider2.get()} was credited from your bank account XXXXXXr40")
#     tsmg.showinfo("Message",f"Ruppes {myslider2.get()} was credited from your bank account XXXXXXr40")

# # myslider=Scale(root,from_=0,to=100)
# # myslider.pack()

# Label(root,text="Contribute to the 'Swachh Bharat' Misson.",font="comicsans 16 bold").pack()
# myslider2=Scale(root,from_=0,to=10000,length=250,width=25,orient=HORIZONTAL,tickinterval=2000)#tickinterval:To display periodic scale values, ticks will be displayed on multiples of given value
# # myslider2.set(100)#sets the intial value of the slider
# myslider2.pack()
# Button(root,text="Pay",pady=20,padx=100,bg="green",command=money).pack()


# root.mainloop()

#*************************************************************

#radio button tutorial: if one is selected,then other unselect

# import tkinter.messagebox as tsmg
# root=Tk()
# root.geometry("755x523")
# root.title("RadioButton Tutorial")

# def order():
#     tsmg.showinfo("Message",f"We have recived your order no.{var.get()}.\nThanks for Ordering.")

# var=IntVar()#you can also use string value 
#var.set(1)#you can set the value using set()
# Label(root,text="What would you like to have?",font="lucida 19 bold").pack(anchor="w")
# radio=Radiobutton(root,text="1.Dosa",padx=14,pady=8,variable=var,value=1).pack(anchor="w")
# radio=Radiobutton(root,text="2.Samosa",padx=14,pady=8,variable=var,value=2).pack(anchor="w")
# radio=Radiobutton(root,text="3.Pani puri",padx=14,pady=8,variable=var,value=3).pack(anchor="w")
# radio=Radiobutton(root,text="4.Aloo Tikki",padx=14,pady=8,variable=var,value=4).pack(anchor="w")

# # using for loop
# l=['dosa','samosa','Pani puri','Aloo Tikki']
# i=0
# for item in  l:
#     radio=Radiobutton(root,text=item,padx=14,pady=8,variable=var,value=i+1).pack()
#     i=i+1

# Button(text="Order Now",command=order).pack()
    

# root.mainloop()

#**************************************************************

# #Listbox
# # The ListBox widget is used to display different types of items. These items must be of the same type of font and having the same font color. The items must also be of Text type.Inside a list

# root=Tk()
# root.geometry("455x233")
# root.title("Listbox Tutorial")

# def add():
#     global i#to modify the global variable inside the function
#     lbx.insert(ACTIVE,f"{i}")#ACTIVE:added after a selected menu
#     i+=1
# i=0
# #empty listbox
# lbx=Listbox(root)
# lbx.pack()

# lbx.insert(END,"Listbox")#END:THis is printed after the end item in the list

# Button(root,text="Add Item",command=add).pack()

# root.mainloop()

#***************************************************

# #Scrollbar
# # For connecting scrollbar to a widget
# # 1.widget(yscrollcommand=scrollbar.set)
# # 2.Scrollbar.config(command=widget.yview)

# root=Tk()
# root.geometry("455x233")
# root.title("Scrollbar tutorial")

# scrollbar=Scrollbar(root)
# scrollbar.pack(side=RIGHT,fill=Y)

# # lbx=Listbox(root,yscrollcommand=scrollbar.set)
# # for i in range(334):
# #     lbx.insert(END,f"Item {i}")
# # lbx.pack(fill=BOTH)#BOTH:fill x & y

# # scrollbar.config(command=lbx.yview)

# #to make a sample notepad
# text=Text(root,yscrollcommand=scrollbar.set)
# text.pack(fill=BOTH)
# scrollbar.config(command=text.yview)


# root.mainloop()

#******************************************************

#satusbar-it is not a widget you have to create it manually

# def upload():
#     statusvar.set("Busy....")
#     sbar.update()#to update the status bar
#     import time
#     time.sleep(2)
#     statusvar.set("Ready Now")
# root=Tk()
# root.geometry("455x233")
# root.title("Scrollbar tutorial")

# statusvar=StringVar()
# statusvar.set("Ready")
# sbar=Label(root,textvariable=statusvar,relief=SUNKEN,anchor=W)
# sbar.pack(side=BOTTOM,fill=X)
# Button(root,text="Upload",command=upload).pack()
# root.mainloop()

#*******************************************

#using class and aobjects to create gui's

# class GUI(Tk):
#     def __init__(self):#root is self inside the class
#         super().__init__()#superclass is used to refer to the parent class or superclass.It allows you to call methods defined in the superclass from the subclass,enabling you to extend and customize the functionality inherited from the parent class
#         self.geometry("744x377")

#     def status(self):
#         self.var=StringVar()
#         self.var.set("Ready")
#         self.statusbar=Label(self,textvar=self.var,relief=SUNKEN,anchor=W)
#         self.statusbar.pack(side=BOTTOM,fill=X)

#     def click(self):
#         print('Button Clicked')

#     def createbutton(self,inptext):
#         Button(text=inptext,command=self.click).pack()

# #main body
# if __name__=='__main__':
#     window=GUI()#root is window inside the main body
#     window.status()
#     window.createbutton("Press")
#     window.mainloop()

#*****************************************************************************

#Tkinter Tips ,Tricks

root=Tk()
root.geometry("655x444")
root.title("Paras GUI")
# to change the icon photo
root.wm_iconbitmap("1.ico")#.ico
# photo=PhotoImage(file="files.png")#.png
# root.iconphoto(False,photo)#photo is not saved

# to change the background
root.configure(bg="red")

#to get  monitor screen width and heigth
width=root.winfo_screenwidth()
heigth=root.winfo_screenheight()

print(f"{width}x{heigth}")

#root.destroy :to destroy the current interface
Button(text="Close",command=root.destroy).pack()
root.mainloop()