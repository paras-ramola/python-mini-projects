# from  tkinter import *

# def click(event):
#     global scvalue
#     text=event.widget.cget("text")#event.widget is a method that returns the widget where the event occurred
#     #cget=widget(button) se us widget ka  text nikalti h
#     if text=="=":
#         if scvalue.get().isdigit():#if value is digit
#             value=int(scvalue.get())
#         else:#if value is an expression eg.3+5
#             try:
#                 value=eval(screen.get())#eval:evalutes an expression in python
#             except Exception as e:
#                 print(e)
#                 value="Error"
#         scvalue.set(value)
#         screen.update()
#     elif text=="C":
#         scvalue.set("")
#         screen.update()
#     else:
#         scvalue.set(scvalue.get()+text)
#         screen.update()

# root=Tk()
# root.geometry("400x500")
# root.title("Calculator")
# root.wm_iconbitmap("calci.ico")

# #entry space
# scvalue=StringVar()
# scvalue.set("")
# screen=Entry(root,textvariable=scvalue,font="lucida 50 bold")
# screen.pack(fill=X,padx=10,ipadx=8,pady=10)

# f1=Frame(root,bg="grey")
# b=Button(f1,text="C",font="lucida 30 bold",padx=5,pady=2)
# b.pack(side=LEFT,padx=10,pady=8)
# b.bind("<Button-1>",click)#binding the button with event
# b=Button(f1,text="%",font="lucida 30 bold",padx=5,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="/",font="lucida 30 bold",padx=10,pady=2)
# b.pack(side=LEFT,padx=20,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="*",font="lucida 30 bold",padx=5,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# f1.pack()

# f1=Frame(root,bg="grey")
# b=Button(f1,text="7",font="lucida 30 bold",padx=8,pady=2)
# b.pack(side=LEFT,padx=10,pady=8)
# b.bind("<Button-1>",click)
# b=Button(f1,text="8",font="lucida 30 bold",padx=7,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="9",font="lucida 30 bold",padx=7,pady=2)
# b.pack(side=LEFT,padx=20,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="-",font="lucida 30 bold",padx=7,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# f1.pack()

# f1=Frame(root,bg="grey")
# b=Button(f1,text="4",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=10,pady=8)
# b.bind("<Button-1>",click)
# b=Button(f1,text="5",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="6",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=20,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="+",font="lucida 30 bold",padx=7,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# f1.pack()

# f1=Frame(root,bg="grey")
# b=Button(f1,text="1",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=10,pady=8)
# b.bind("<Button-1>",click)
# b=Button(f1,text="2",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="3",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=20,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="=",font="lucida 30 bold",padx=7,pady=2,relief=SUNKEN)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# f1.pack()

# root.mainloop()

#*********************************************************

from  tkinter import *

def click(event):
    global scvalue
    text=event.widget.cget("text")#event.widget is a method that returns the widget where the event occurred
    #cget=widget(button) se us widget ka  text nikalti h
    if text=="=":
        if scvalue.get().isdigit():#if value is digit
            value=int(scvalue.get())
        else:#if value is a nexpression eg.3+5
            try:
                value=eval(screen.get())#evalutes an expression in python
            except Exception as e:
                print(e)
                value="Error"
        scvalue.set(value)
        screen.update()
    elif text=="C":
        scvalue.set("")
        screen.update()
    else:
        scvalue.set(scvalue.get()+text)
        screen.update()

root=Tk()
root.geometry("400x500")
root.title("Calculator")
root.wm_iconbitmap("calci.ico")

#entry space
scvalue=StringVar()
scvalue.set("")
screen=Entry(root,textvariable=scvalue,font="lucida 50 bold")
screen.pack(fill=X,padx=10,ipadx=8,pady=10)

for i in range(0,5):
    f1=Frame(root,bg="grey")
    b=Button(f1,text="C",font="lucida 30 bold",padx=5,pady=2)
    b.pack(side=LEFT,padx=10,pady=8)
    b.bind("<Button-1>",click)
    b=Button(f1,text="%",font="lucida 30 bold",padx=5,pady=2)
    b.pack(side=LEFT,padx=10,pady=6)
    b.bind("<Button-1>",click)
    b=Button(f1,text="/",font="lucida 30 bold",padx=10,pady=2)
    b.pack(side=LEFT,padx=20,pady=6)
    b.bind("<Button-1>",click)
    b=Button(f1,text="*",font="lucida 30 bold",padx=5,pady=2)
    b.pack(side=LEFT,padx=10,pady=6)
    b.bind("<Button-1>",click)
    f1.pack()

# f1=Frame(root,bg="grey")
# b=Button(f1,text="7",font="lucida 30 bold",padx=8,pady=2)
# b.pack(side=LEFT,padx=10,pady=8)
# b.bind("<Button-1>",click)
# b=Button(f1,text="8",font="lucida 30 bold",padx=7,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="9",font="lucida 30 bold",padx=7,pady=2)
# b.pack(side=LEFT,padx=20,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="-",font="lucida 30 bold",padx=7,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# f1.pack()

# f1=Frame(root,bg="grey")
# b=Button(f1,text="4",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=10,pady=8)
# b.bind("<Button-1>",click)
# b=Button(f1,text="5",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="6",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=20,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="+",font="lucida 30 bold",padx=7,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# f1.pack()

# f1=Frame(root,bg="grey")
# b=Button(f1,text="1",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=10,pady=8)
# b.bind("<Button-1>",click)
# b=Button(f1,text="2",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="3",font="lucida 30 bold",padx=6,pady=2)
# b.pack(side=LEFT,padx=20,pady=6)
# b.bind("<Button-1>",click)
# b=Button(f1,text="=",font="lucida 30 bold",padx=7,pady=2,relief=SUNKEN)
# b.pack(side=LEFT,padx=10,pady=6)
# b.bind("<Button-1>",click)
# f1.pack()

root.mainloop()