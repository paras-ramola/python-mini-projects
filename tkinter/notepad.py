from tkinter import *
from tkinter.messagebox import showinfo
from tkinter.filedialog import askopenfilename,asksaveasfilename
import os
def newfile():
    global file
    root.title("Untitled-Notepad")
    file=None
    TextArea.delete(1.0,END)
def openfile():
    global file 
    file=askopenfilename(defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
    if file=="":#if nothing to open
        file=None
    else:
        root.title(os.path.basename(file)+"-Notepath")#os.path.basename() method in Python is used to get the base name in specified path.
        TextArea.delete(1.0,END)
        f=open(file,"r")
        TextArea.insert(1.0,f.read())#insert the char from the file from 1 line ,1 char (1.0) till where file can read()
        f.close()
def savefile():
    global file
    if file==None:
        file=asksaveasfilename(initialfile='Untitled.txt',defaultextension=".txt",filetypes=[("All Files","*.*"),("Text Documents","*.txt")])
        if file=="":#if file is not selected
            file=None
        else:#if file is selected
            #save as a new file
            f=open(file,"w")
            f.write(TextArea.get(1.0,END))
            f.close()
            root.tile(os.path.basename(file)+"-Notepad")
            print("File Saved")
    else:#save the file
        f=open(file,"w")
        f.write(TextArea.get(1.0,END))
        f.close()

    
def quitApp():
    pass
def cut():
    TextArea.event_generate(("<<Cut>>"))#.event_generate(("<< >>")) automattically handle the command
def copy():
     TextArea.event_generate(("<<Copy>>"))
def paste():
     TextArea.event_generate(("<<Paste>>"))
def about():
    showinfo("About","""Created by-Paras\nDate -19.10.23\nLanguage-Pyhton""")


root=Tk()
root.geometry("755x523")
root.wm_iconbitmap("notepad.ico")

#Add Text area
TextArea=Text(root,font="lucida 13")
file=None#pointing to the file opened in the notepad
TextArea.pack(expand=True,fill=BOTH)#expand=True:parent ki puri width le lega Textarea

#Creating a Menubar
Menubar=Menu(root)

#filemenu starts
Filemenu=Menu(Menubar,tearoff=0)
#to open new file
Filemenu.add_command(label="New",command=newfile)
#to open already existing file
Filemenu.add_command(label="Open",command=openfile)
#to save the current file
Filemenu.add_command(label="Save",command=savefile)
Filemenu.add_separator()
Filemenu.add_command(label="Exit",command=quitApp)

Menubar.add_cascade(label="File",menu=Filemenu)
root.config(menu=Menubar)

#edit menu starts
Editmenu=Menu(Menubar,tearoff=0)
#to add cut,copy,paste
Editmenu.add_command(label="Cut",command=cut)
Editmenu.add_command(label="Copy",command=copy)
Editmenu.add_command(label="Paste",command=paste)

Menubar.add_cascade(label="Edit",menu=Editmenu)
root.config(menu=Menubar)

#Help menu starts
Helpmeu=Menu(Menubar,tearoff=0)
Helpmeu.add_command(label="About Notepad",command=about)
# Helpmeu.add_command(label="",command=)
# Helpmeu.add_command(label="",command=)

Menubar.add_cascade(label="Help",menu=Helpmeu)
root.config(menu=Menubar)

#adding scrollbar
scrlbar=Scrollbar(TextArea)
scrlbar.pack(side="right",fill=Y)
scrlbar.config(command=TextArea.yview)
TextArea.config(yscrollcommand=scrlbar.set)
root.mainloop()