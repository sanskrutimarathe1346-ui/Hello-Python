# DataFlair Guide for Countdown Clock and Timer
# Import necessary modules
#from plyer import notification 
from tkinter import messagebox
from tkinter import *
import time

# Assign class and set dimensions of the interface
window = Tk()
window.geometry("300x200")
window.title("DataFlair-Countdown timer and notification")

# Function to activate timer and show notifications once timer is up
def timer(timer_time): 
    if timer_time > 0:
        hour= 0
        min = 0 
        sec = 0    

        min, sec = divmod(timer_time, 60)
        hour, min = divmod(min, 60) 

        # Set the declared variables with the new values to display                
        hours.set(hour)
        mins.set(min)
        secs.set(sec)

        window.update()

        # Decrement the timer value by 1
        window.after(1000, timer, timer_time - 1)  # Schedule the next update after 1000 milliseconds (1 second)

    else:
        # Create a desktop notification
        notification.notify(
            # Title of the notification,
            title="TIMER ALERT",
            # Body of the notification
            message="Hey amigo!\nDid you do what you wanted to achieve? \nIf not, try again with a new timer",
            app_icon="/home/deepika/Downloads/internship/countdown_timer/pictures/bell.ico",
            # Notification stays for 30 seconds
            timeout=30,
        )
        # This notification is provided by tkinter with the created app
        messagebox.showinfo(message="Timer Complete!")

# Remove the placeholders for every entry field based on click    
def h_click(event):
    hour_entry.delete(0, 'end')         
def m_click(event):
    min_entry.delete(0, 'end')
def s_click(event):    
    sec_entry.delete(0, 'end')

# Label for displaying the title of the app
title_label_1 = Label(window, text="DataFlair Countdown timer with notification", font=("Gayathri", 11)).pack()
title_label_2 = Label(window, text="Put 0 in fields not of use", font=("Gayathri", 10)).pack()

# Variables using which the timer is updated in the function
hours = IntVar()
mins = IntVar()
secs = IntVar()

# To read user input for hours, minutes, and seconds
hour_entry = Entry(window, width=3, textvariable=hours, font=("Ubuntu Mono", 18))
min_entry = Entry(window, width=3, textvariable=mins, font=("Ubuntu Mono", 18))
sec_entry = Entry(window, width=3, textvariable=secs, font=("Ubuntu Mono", 18))

# Placeholder for the entry widgets
hour_entry.insert(0, 0)
min_entry.insert(0, 0)
sec_entry.insert(0, 0)

# Positioning the entry widgets.
hour_entry.place(x=80, y=40)
min_entry.place(x=130, y=40)
sec_entry.place(x=180, y=40)

# To link the defined placeholder removal functions on mouse click
hour_entry.bind("<1>", h_click)
min_entry.bind("<1>", m_click)
sec_entry.bind("<1>", s_click)

# Button to activate the timer function
button = Button(window, text='Activate Timer', bg='Red', command=lambda: timer(int(hour_entry.get()) * 3600 + int(min_entry.get()) * 60 + int(sec_entry.get()))).pack(pady=40)

# Close the window and exit the app
window.mainloop()
