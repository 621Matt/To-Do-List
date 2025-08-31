from tkinter import *

# class Task:
#     def __init__(self, info, complete):
#         self.info = info
#         self.complete = complete

def addTask():
    x = IntVar()
    checkbox = Checkbutton(window, text=thing.get(), variable = x)
    checkbox.pack()
    tasks.append(checkbox)

def removeTask():
    # remove selected task

def clearTasks():
    for i in tasks:
        if isinstance(i, Checkbutton):
            i.pack_forget()
            i.destroy()




tasks = []




window = Tk() #widow instance
window.geometry("420x420")
window.title("ToDo List")

window.resizable(False, False) #prevents resize

# Changes Program Icon
icon = PhotoImage(file="images/task-checklist.png")
window.iconphoto(True, icon)

#Program Features
thing = Entry(window, width=30, borderwidth=5)
thing.pack()

add = Button(window, text="Add Task")
add.config(command=addTask)
add.pack()

clear = Button(window, text="Clear Tasks")
clear.config(command=clearTasks)
clear.pack()


# remove = Button(window, text="Remove Task")
# remove.config(command=removeTask)
# remove.pack()



# listbox = Listbox(window, height= 10, width = 15)
# listbox.pack()

window.mainloop() #places window
