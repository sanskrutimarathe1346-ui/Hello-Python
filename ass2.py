import tkinter as tk
root=tk.Tk()
root.title("Practical 2")
root.configure(bg="purple")
root.resizable(True,True)
root.geometry('500x500+700+50')
label1=tk.Label(root,text="Hello world",font=("Arial", 12, "bold"),fg="red",bg="yellow",width=20,height=10,bd=5,relief=tk.RAISED)
label2=tk.Label(root,text="Sanskruti")
label1.pack()
label2.place(x=30, y=20)
root.mainloop()

