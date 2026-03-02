from tkinter import *
root = Tk()

def ifClick():
    whenClicked = Label(root, text="You've just clicked the button")
    whenClicked.pack()

mainButton = Button(root, text="Click Here", command=ifClick)
mainButton.pack()

root.mainloop()