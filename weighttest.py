from tkinter import *
import time
from tkinter.ttk import *
root=Tk()
root.geometry("400x340")
root.title("Weight Tester")
Label(root, text="Let's check your health.").pack(pady=10)
Label(root, text="Enter Weight:").place(x=20, y=50)
Label(root, text="Enter Height:").place(x=20, y=120)
W=Entry(root, validate= "focusin")
W.place(x=120, y=50)
H=Entry(root, validate= "focusin")
H.place(x=120, y=120)
Button(root, text="See Results").place(x=140, y=190)
wunit=StringVar()
Wu=OptionMenu(root, values=["kg", "gm", "pounds"], variable=wunit)
Wu.place(x=200, y=50)
root.mainloop()