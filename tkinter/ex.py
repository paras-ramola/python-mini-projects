from tkinter import *

#********************************************************
#newspaper
# from PIL import ImageTk ,Image
# def space(text):
#     final_text=""
#     for i in range(0,len(text)):
#         final_text+=text[i]
#         if i%100==0 and i!=0:
#             final_text+='\n'
#     return final_text


# root=Tk()
# root.geometry("1000x800")
# root.title("NewsPaper")
# w=Scrollbar(root,width=50)
# title1=Label(root,text="Times of Bharat",font="Comicsans 20 bold")
# title2=Label(root,text="November 2,2023")
# title1.pack()
# title2.pack()
# texts=[]
# photos=[]

# for i in range(0,3):
#     with open(f"{i+1}.txt") as f:
#         text=f.read()
#         texts.append(space(text))

#     img=Image.open(f"{i+1}.jpg")
#     resize_img=img.resize((350,200))
#     photos.append(ImageTk.PhotoImage(resize_img))



# f1=Frame(root,width=800,height=200,borderwidth=9,relief=SUNKEN)
# f1.pack(anchor='w')
# Label(f1,text="Windy Weather",font="Comicsans 10 bold").pack(side=TOP,anchor="w")
# Label(f1,text=texts[0],padx=40).pack(side=LEFT)
# Label(f1,image=photos[0]).pack(side="right")


# f2=Frame(root,width=800,height=200)
# f2.pack(anchor='w')
# Label(f2,text="Space",font="Comicsans 10 bold",pady=42).pack(side=TOP,anchor="w")
# Label(f2,text=texts[1],padx=40).pack(side=LEFT)
# Label(f2,image=photos[1]).pack(side="right")

# f3=Frame(root,width=800,height=200)
# f3.pack(anchor='w')
# Label(f3,text="Sports",font="Comicsans 10 bold",padx=42).pack(side=TOP,anchor="w")
# Label(f3,text=texts[2],padx=40).pack(side=LEFT)
# Label(f3,image=photos[2]).pack(side="right")

# w.pack(side=RIGHT,fill=Y)


# root.mainloop()

#**********************************************
#create  a gui window which takes as input ->width and height and upon clicking apply ,it should be able to change its size accordingly.
from tkinter import *
root=Tk()
root.geometry("535x235")
root.title("Resize Window")

def change():
    i=wvalue.get()
    j=hvalue.get()
    root.geometry(f"{i}x{j}")
Label(text="To Resize WIndow:",font="comicsans 20 bold").grid(column=3)
w=Label(root,text="Width:")
h=Label(root,text="Heigth:")

w.grid(row=1,column=1)
h.grid(row=2,column=1)

wvalue=IntVar()
hvalue=IntVar()

wentry=Entry(root,textvariable=wvalue)
hentry=Entry(root,textvariable=hvalue)

wentry.grid(row=1,column=2)
hentry.grid(row=2,column=2)

Button(root,text="Submit",command=change).grid(row=4,column=2)
root.mainloop()
