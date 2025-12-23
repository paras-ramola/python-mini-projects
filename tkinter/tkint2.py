#Accepting User Input in Tkinter Form
from tkinter import *
# def getvals():
#     print(f"{namevalue.get(),phonevalue.get(),gendervalue.get(),emgvalue.get(),paymentmodevalue.get(),foodservicevalue.get()}")
#     with open("records.txt","a") as f:#saves in a file
    
#         f.write(f":{namevalue.get(),phonevalue.get(),gendervalue.get(),emgvalue.get(),paymentmodevalue.get(),foodservicevalue.get()}\n")
        
# root=Tk()
# root.geometry("655x344")

# #heading
# Label(root,text="Welcome to Ezy Travels",font="Comicsans 16 bold",pady=10).grid(row=0,column=3)

# #Text for form
# name=Label(root,text="Name:")
# phone=Label(root,text="Phone:")
# gender=Label(root,text="Gender:")
# emg=Label(root,text="Emergency Contact:")
# paymentmode=Label(root,text="Payment Mode:")

# # Pack text of our form
# name.grid(row=1,column=2)
# phone.grid(row=2,column=2)
# gender.grid(row=3,column=2)
# emg.grid(row=4,column=2)
# paymentmode.grid(row=5,column=2)

# #Tkinter variables for storing enteries
# namevalue=StringVar()
# phonevalue=StringVar()
# gendervalue=StringVar()
# emgvalue=StringVar()
# paymentmodevalue=StringVar()
# foodservicevalue=IntVar()#for checkbutton

# #entries of our form
# nameentry=Entry(root,textvariable=namevalue)
# phoneentry=Entry(root,textvariable=phonevalue)
# genderentry=Entry(root,textvariable=gendervalue)
# emgentry=Entry(root,textvariable=emgvalue)
# paymentmodeentry=Entry(root,textvariable=paymentmodevalue)

# #Packing our Entries
# nameentry.grid(row=1,column=3)
# phoneentry.grid(row=2,column=3)
# genderentry.grid(row=3,column=3)
# emgentry.grid(row=4,column=3)
# paymentmodeentry.grid(row=5,column=3)

# #checkbox &Packing it
# foodservice=Checkbutton(text="Want to Pre-Book your Seats?",pady=10,fg="red",variable=foodservicevalue).grid(row=6,column=3)

# #Submit Button and Packing it
# Button(root,text="Submit",command=getvals).grid(row=7,column=3)

# root.mainloop()

#Q.write a code to increase the value of variable each time the function is called 

#*****************************************************************

#CANVAS

# root=Tk()

# Canvas_width=800
# canvas_heigth=400

# root.geometry(f"{Canvas_width}x{canvas_heigth}")
# #giving space to draw canvas shapes ,lines ,etc 
# can_widget=Canvas(root,width=Canvas_width,height=canvas_heigth)
# can_widget.pack()

# #jo bhi propert baad hum badd m use krenge vo pehli vli ke uper print hogi
# #the line goes from the point x1,y1 to x2,y2
# can_widget.create_line(0,0,800,400,fill="red")
# can_widget.create_line(0,400,800,0,fil="blue")

# #to create a rectangle->cord. of top left and cord of top rigth
# can_widget.create_rectangle(0,0,600,200,fill="yellow")

# #to write a text->(x,y,text="")
# can_widget.create_text(200,200,text="Canvas",font="coicsansms 20 bold")

# #takes the cord. of rectangle(x1,y1 & x2,y2) which will fit the oval
# can_widget.create_oval(0,100,500,400,fill="white")
# root.mainloop()

#***************************************************************

#EVENTS
# The event is the mouse operation by the user/how user interact with interface
#there are many events variable in tkinter*read from documentation

# #argumnet "(event)" is imp

# def func(event):
#     print("It works!")
#     print(f"You clicked on the button at {event.x},{event.y}")
#     #{event.x},{event.y}->tells the cordinates of the button
# root=Tk()
# root.title("Events")
# root.geometry("644x343")

# widget=Button(root,text="Press")
# widget.pack()

# #binding the widget(button) to the event 
# widget.bind('<Button-1>',func)#single click
# widget.bind('<Double-1>',quit)#double click

# root.mainloop()

#*****************************************************************
#Menus & Submenus

root=Tk()
root.geometry("755x566")
root.title("Pycharm GUI")

def myfile():
    print("FIle is Created")

#to create a non drop-drown menu
# demo_menu=Menu(root)#to make a menu in a root
# #.add_command(label="")
# demo_menu.add_command(label="File",command=myfile)
# demo_menu.add_command(label="Exit",command=quit)

# root.config(menu=demo_menu)#to pack the menu

mainmenu=Menu(root)

m1=Menu(mainmenu,tearoff=0)#to make menu i.e m1 inside mainmenu
#tearoff-to remove the horizontall bar from m1 menu
m1.add_command(label="New File",command=myfile)#sub-menu inside m1
m1.add_command(label="New Text File",command=myfile)#sub menu inside m1
m1.add_command(label="Open File",command=myfile)
m1.add_separator()#adds a line seprating the menu 
m1.add_command(label="Help")

root.config(menu=mainmenu)#to pack mainmenu

mainmenu.add_cascade(label="File",menu=m1)

m2=Menu(mainmenu,tearoff=0)
m2.add_command(label="Undo",command=myfile)
m2.add_command(label="Redo",command=myfile)
m2.add_separator()
m2.add_command(label="Cut",command=myfile)
m2.add_command(label="Paste")

root.config(menu=mainmenu)

mainmenu.add_cascade(label="Edit",menu=m2)
mainmenu.add_command(label="Exit",command=quit)

root.mainloop()