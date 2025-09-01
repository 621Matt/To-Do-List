from tkinter import messagebox
from customtkinter import *
import datetime

def addTask():
    x = IntVar()
    box = CTkFrame(window2)
    
    if newTask.get() == '':
        messagebox.showinfo("Info", "Enter a task!")
    else:
        checkbox = CTkCheckBox(box, text=newTask.get(), variable = x, text_color='white', width=150, fg_color='#3E2F5B')
        remove = CTkButton(box, text="X", command=box.destroy, width=20, fg_color='#3E2F5B')

        checkbox.pack(side='left')
        remove.pack(side='right')
        box.pack(pady=4)

        newTask.delete(0, END)

    tasks.append(checkbox)

    x2.destroy()

def clock():
    time = datetime.datetime.now().strftime("%a, %b %d %Y")
    clock_label.configure(text=f"{time}")
    window.after(200, clock)

# def updateProgress():
#     for i in range(len(tasks)):
#         progress.step(1)
#         window.update_idletasks()
    

 
    

# def clearTasks():
#     for i in tasks:
#         if isinstance(i, Checkbutton):
#             i.pack_forget()
#             i.destroy()




tasks = []




window = CTk() #widow instance
window.geometry("420x420")
# window.config(background="#4D7EA8")
window.title("ToDo List")
title = CTkLabel(window, text="To-Do List Program", font=('', 30))
title.pack(pady=10)

clock_label = CTkLabel(window, font=('', 16))
clock_label.pack(pady=5)
clock()

window.resizable(False, False) #prevents resize

# Changes Program Icon
# icon = PhotoImage(file="images/task-checklist.png")
# window.iconphoto(True, icon)



#Program Features
# progress = CTkProgressBar(window, orientation='horizontal')
# progress.pack(padx=10, pady=10)





newTask = CTkEntry(window)
newTask.pack()

# add = Button(window, text="Add Task")
add = CTkButton(window, text="Add Task", width=30,  fg_color='#3E2F5B')
add.configure(command=addTask)
add.pack(pady=8)

CTkLabel(window, text="Current Tasks", font=('', 20)).pack()



window2 = CTkScrollableFrame(window)
window2.pack()



# Display message when 0 tasks
x2 = CTkLabel(window2, text="No Tasks")
x2.pack()

if window2.winfo_children() == None:
    x2.pack()

# else:
#     x.master.destroy()


# clear = Button(window, text="Clear Tasks")
# clear.config(command=clearTasks)
# clear.pack()



# window.after(500, window.update_idletasks())
window.mainloop() #places window
