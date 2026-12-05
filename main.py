import tkinter as tk
window=tk.Tk()
window.title("Binding")
window.geometry("300x400")
def key_pressed(event):
    print("you have pressed : ",event.char)
def mouse_click(event):
    print("mouse clicked")
    print("x:",event.x)
    print("y:",event.y)
window.bind("<Key>",key_pressed)
window.bind("<Button-1>",mouse_click)
window.mainloop()