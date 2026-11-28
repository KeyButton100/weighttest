from tkinter import *
import time
from tkinter import messagebox
from tkinter.ttk import *
root=Tk()
root.geometry("400x340")
root.title("Weight Tester")
Label(root, text="Let's check your health.").pack(pady=10)
Label(root, text="Enter Weight:").place(x=20, y=50)
Label(root, text="Enter Height:").place(x=20, y=120)

def calculateBMI():
    weight=float(W.get())
    height=float(H.get())
    unitw=Wu.get()
    unith=Hu.get()
    if Wu=="gm":
        weight=weight/1000
    elif Wu=="pounds":
        weight=weight*0.45359237
    if Hu=="cm":
        height=height/100
    elif Hu=="feet":
        height=height*0.3048
    elif Hu=="inches":
        height=height*0.0254
    BMI=(weight/(height*height))
    if BMI<18.5:
        messagebox.showinfo(f"Your BMI is {BMI}", "Your are underweight. Please get more weight.")
    elif BMI<24.9:
        messagebox.showinfo(f"Your BMI is {BMI}", "You are healthy.")
    elif BMI<29.9:
        messagebox.showinfo(f"Your BMI is {BMI}", "You are overweight. It is alarming.")
    elif BMI<34.9:
        messagebox.showwarning(f"Your BMI is {BMI}", "You are class 1 obese. It is still managable.")
    elif BMI<39.9:
        messagebox.showwarning(f"Your BMI is {BMI}", "You are class 2 obese. It is high time.")
    elif BMI>=39.9:
        messagebox.showwarning(f"Your BMI is {BMI}", "You are class 3 obese. Please go to a doctor.")

W=Entry(root, validate= "focusin")
W.place(x=120, y=50)
H=Entry(root, validate= "focusin")
H.place(x=120, y=120)
Button(root, text="See Results", command=calculateBMI).place(x=140, y=190)
wunit=StringVar()
listw=["kg", "gm", "pounds"]
wunit.set("select the unit")
Wu=Combobox(root, values=listw, textvariable=wunit)
Wu.place(x=200, y=50)
Wu.current(0)
hunit=StringVar()
listh=["cm", "m", "feet", "inches"]
hunit.set("select the unit")
Hu=Combobox(root, values=listh, textvariable=hunit)
Hu.place(x=200, y=120)
Hu.current(0)
root.mainloop()