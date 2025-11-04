from tkinter import *


def convert():
    celcius = tempcel.get()
    if(celcius.replace(".","",1).isdigit()):
        Farenheigt = (float(celcius)* 9/5 + 32)
        tempfar.config(text = "Tempreture in Farenheit is:"+str(Farenheigt))

    








window = Tk()
window.title("temp converter")
window.geometry("500x400")
window.config(bg = "light blue")


title =Label(window, text = "degrees -> farenheit",font = "Ariel",fg = "grey",bg= "light blue",pady = 20)
title.pack()

inputframe = Frame(window,bg = "light blue")
inputframe.pack(pady = 20)

title2=Label(inputframe,text = "enter temp here",font= "courier",fg = "grey",bg = "light blue" )
title2.grid(row = 0,column= 0)

tempcel = Entry(inputframe,width = 20)
tempcel.grid(row=0,column = 1)

tempfar = Label(inputframe,fg = "black",bg = "light blue")
tempfar.grid(row =2,column=2)

button = Button(inputframe,bg = "light blue",fg = "black",text = "CONVERT",width = 10, command = convert)
button.grid(row = 4,column= 1)

window.mainloop()