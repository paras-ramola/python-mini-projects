#Basic/Blank user interface

from tkinter import *

# var_root=Tk()#it makes a gui base

# # in dono line ke bich me hume apna bsic code likhna hota h
# var_root.mainloop()
#**********************************************************

#label,geometry

# from tkinter import *
# var_root=Tk()#it makes a gui base
# #gui logic

# #(HeigthxWidth)
# var_root.geometry("664x444")#to adjust he size of the interface

# #to fix the min and max size
# #(heigth,width)
# var_root.minsize(334,223)
# var_root.maxsize(887,644)




# # label is a widget that user can't interact with
# var1_root=Label(text="Hello Users")
# var1_root.pack()
# var_root.mainloop()

#***********************************************************

#tkinter does not support .jpg image,therefore we use :
# from PIL import ImageTk,Image#for images(.jpg)
# var_root=Tk()
# var_root.geometry("1200x1000")
# # var_root.minsize(2000,1800)
# photo=Image.open("1.jpg")
# resize_image = photo.resize((1000,800))#if you want to resize your pic
 
# img = ImageTk.PhotoImage(resize_image)
# photo_label=Label(image=img)
# photo_label.pack()

# var_root=mainloop()

#************************************************************************
# root=Tk()
# root.geometry("743x444")
# root.title("Paras GUI")#to set the title

# #Important Label Options
# # text->adds the 
# # Text->backgroud
# # fg->foreground
# # font->sets the Font 
# # 1.font=("comicsans",16,"bold")
# # 2.font="comicsans 16 bold"
# # padx->x padding
# # pady->y padding
# # relief->border styling->SUNKEN,RAISED,GROOVE,RIDGE

# heading=Label(text="Porsche 911",bg="blue",fg="red",font=("comicsans",32,"bold"))
# heading.pack()
# text_label=Label(text="""   
# The Porsche 911 (pronounced Nine Eleven \nor in German: Neunelf) is a two-door 2+2 high performance \nrear-engined sports car introduced in September 1964 by Porsche \nAG of Stuttgart, Germany. It has a rear-mounted flat-six engine \nand originally a torsion bar suspension. The car has been \ncontinuously enhanced through the years but the basic concept has \nremained unchanged.[1] The engines were air-cooled until the \nintroduction of the 996 series in 1998.[2][3]

# The 911 has been raced extensively by private and factory teams, \nin a variety of classes. It is among the most successful \ncompetition cars. In the mid-1970s, the naturally aspirated 911 \nCarrera RSR won world championship races including Targa Florio \nand the 24 Hours of Daytona. """,bg="blue",fg="white",padx=150,pady=40,font="comicsans 16 bold",borderwidth=50,relief=GROOVE)


# #IMportant Pack options
# #ANCHOR->"ne","nw","se","sw"
# #side->TOP,BOTTOM,Left,RIGTH
# #fill->X,Y
# text_label.pack(side=RIGHT,anchor="nw",fill=Y,padx=40,pady=90)
# root.mainloop()


#*************************************************************
#FRAMES
# root=Tk()
# root.geometry("655x333")
# f1=Frame(root,bg="grey",borderwidth=6,relief=SUNKEN)
# f1.pack(side=LEFT,fill="y")
# f2=Frame(root,bg="grey",borderwidth=6,relief=SUNKEN)
# f2.pack(side=TOP,fill="x")
# f3=Frame(root,bg="grey",borderwidth=6,relief=SUNKEN)
# f3.pack(fill="x")
# f4=Frame(root,bg="grey",borderwidth=6,relief=SUNKEN)
# f4.pack(fill="x")


# l=Label(f1,text="Folders",font="Helvetica 16 bold")
# l.pack(anchor="nw",padx=50)
# l=Label(f2,text="File\tEdit\tSelection\tView\tGo\tRun\t")
# l.pack()
# l=Label(f3,text="Code")
# l.pack(anchor="nw",pady=200,padx=150)
# l=Label(f4,text="Terminal")
# l.pack(anchor="nw",pady=170)
# root.mainloop()

#*************************************************************************

#Packing Buttons

# root=Tk()
# root.geometry("655x333")
# f1=Frame(root,borderwidth=6,bg='grey',relief=SUNKEN)
# f1.pack(side=LEFT,anchor='nw')

# #commands->calls the function when a respective button is pressed
# def hello():
#     print("Project Tkinter")
# def name():
#     print("Name is Harry Bhai")

# #button->make buttons
# b1=Button(f1,text="Press",fg="red",command=hello)
# b1.pack(side=LEFT,padx=10,pady=5)
# b2=Button(f1,text="Name",fg="red",command=name)
# b2.pack(side=LEFT,padx=10,pady=5)
# b3=Button(f1,text="NULL",fg="red")
# b3.pack(side=LEFT,padx=10,pady=5)
# root.mainloop()

#******************************************************************

#ENtry widget and Grid Layout
#Grid Layout
 #grid(row=,coloumn=)
 #default=row=0,coloum=0
 
# def getvals():
#     print(f"The username is :{uservalue.get()}")#.get gets us the value of variable
#     print(f"The password is {passvalue.get()}")
# root=Tk()
# root.geometry("655x333")

# user=Label(root,text="username")
# password=Label(root,text="password")
# #grid is also used to pack
# user.grid()#default:row=0,coloum=0
# password.grid(row=1)

# #variable classes in tkinter
# # DoubleVar,BooleanVar,IntVar,StringVar #to store a value
# uservalue=StringVar()
# passvalue=StringVar()

# #entry widget->to enter  value
# userentry=Entry(root,textvariable=uservalue)
# passentry=Entry(root,textvariable=passvalue)

# userentry.grid(row=0,column=1)#to  pack
# passentry.grid(row=1,column=1)#arguments are neccesary

# #a button to submit username & passwords
# Button(text="Submit",command=getvals).grid()#***
# root.mainloop()

#****************************************************************

# Travel Forms uding Checkbuttons & Entry Widget

# def getvals():
#     print("It Works!")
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
# foodservicevalue=IntVar()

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
#checkbutton gives 1 if it is checked
# foodservice=Checkbutton(text="Want to Pre-Book your Seats?",pady=10,variable=foodservicevalue).grid(row=6,column=3)

# #Submit Button and Packing it
# Button(root,text="Submit",command=getvals).grid(row=7,column=3)

# root.mainloop()

#*****************************************************************
