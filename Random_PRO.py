from tkinter import *
from tkinter import messagebox
from tkinter import filedialog
from PIL import Image, ImageTk
import subprocess

# Remember to save it somewhere

iter_1 = 3

def file_lock():
    string = ""
    
    file_path = filedialog.askopenfilename(initialdir="C:\\") # Opens a window to find a file
    if file_path != "":
        for i in ["Administrator", "rchdh"]:
            string = f"icacls \"{file_path}\" /deny \"{i}\":F"
            subprocess.run(string, shell=True, capture_output=True)
        
def file_open():
    string = ""
    
    file_path = filedialog.askopenfilename(initialdir="C:\\")
    
    if (file_path != ""):
        for i in ["Administrator", "rchdh"]:
            string = f"icacls \"{file_path}\" /grant \"{i}\":F"
            subprocess.run(string, shell=True, capture_output=True)
    
    

def submit(event=None): # Make sure it has the event parameter
    global iter_1
    
    if username.get() == "" or username.get() != "rchowdh6":
        messagebox.showerror(title="Error Message", message="Incorrect Username.")
    if password.get() == "" or password.get() != "cltry93":
        messagebox.showerror(title="Error Message", message="Incorrect Password.")    
    if (username.get() == "" or username.get() != "rchowdh6") or (password.get() == "" or password.get() != "cltry93#"):
        if (iter_1 > 1 or iter_1 == 0):
            messagebox.showwarning(title="Error Message", message="You have " + str(iter_1) + " tries left")
        else:
            messagebox.showwarning(title="Error Message", message="You have " + str(iter_1) + " try left")
        iter_1 -= 1
        if (iter_1 == -1):
            window.destroy()
    else:
        window.destroy()
        window_2 = Tk()
        window_2.geometry('220x150')
        window_2.title('Access')
        
        access = Button(window_2, text='Unlock a File', command=file_open)
        lock = Button(window_2, text='Lock a File', command=file_lock)
       
        access.config(width=15, height=2, font=('Ariel', 10, 'bold'))
        lock.config(width=15, height=2, font=('Ariel', 10, 'bold'))
        access.place(x=50, y=20)
        lock.place(x=50, y=80)
        
        window_2.mainloop()
    
        

window = Tk()
window.title("File Protector")
window.geometry('400x150')
image = Image.open('C:\Machine Learning\Cyber\wolf.png')
img = image.resize((40, 40))
photo = ImageTk.PhotoImage(img)

window.iconphoto(True, photo)

header = Label(window,
               text="File Protector",
               font=('Ariel', 20, 'bold'),
               bg='#872006',
               width=400,
               image=photo,
               compound='left')

user = Label(window, text='Username:')
pass_1 = Label(window, text='Password:')

username = Entry()
password = Entry()
username.config(width=30)
password.config(show='*', width=30)


submit_button = Button(window, text='Submit', command=submit)
window.bind("<Return>", submit) # This is for the Enter button
header.pack()
username.place(x=120, y=50)
password.place(x=120, y=80)
user.place(x=40, y=50)
pass_1.place(x=40, y=80)
submit_button.place(x=170, y=110)
window.mainloop()