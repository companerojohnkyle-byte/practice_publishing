from tkinter import *
root = Tk()

fullName = Label(root, text="John Kyle P. Compañero")
programBlock = Label(root, text="BSCPE 1-4")

fullName.grid(row=0, column=0)
programBlock.grid(row=0, column=1)

root.mainloop()