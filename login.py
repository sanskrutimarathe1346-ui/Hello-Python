import tkinter as tk
root=tk.Tk()
root.title("Practical 2")
root.configure(bg="purple")
root.resizable(True,True)
root.geometry('500x500+700+50')
label1=tk.Label(root,text="Login",font=("Helvetica", 16, "italic"),fg="blue",bg="lightgrey",width=20,height=3,bd=10,relief=tk.SUNKEN,borderwidth=4,anchor=tk.CENTER,justify=tk.CENTER,wraplength=150)
label1.place(relx=0.5, rely=0, anchor=tk.N, y=20)
label2=tk.Label(root,text="Username",font=("Helvetica", 16, "italic"),fg="red",bg="yellow",width=10,height=3,bd=10,relief=tk.SUNKEN,borderwidth=4,anchor=tk.CENTER,justify=tk.CENTER,wraplength=150)
label2.place( anchor=tk.N, x=100,y=150)

root.mainloop()

