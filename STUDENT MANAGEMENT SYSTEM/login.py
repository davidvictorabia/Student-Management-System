from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

def login():
    username = usernameEntry.get()
    password = passwordEntry.get()
    
    if username == "" and password == "":
        messagebox.showerror("Error", "Please enter username and password")
    elif username == "David" and password == "1234":
        messagebox.showinfo("Success", "Login successful")
        window.destroy()
        import sms
    else:
        messagebox.showerror("Error", "Invalid username or password")



window = Tk()
window.geometry("1280x720+0+0")
window.title("Login system of Student Management System")

bg_image = Image.open("bg.jpg")

# Resize while keeping aspect ratio
bg_image.thumbnail((1280, 720))

background_photo = ImageTk.PhotoImage(bg_image)

bgLabel = Label(window, image=background_photo)
bgLabel.place(x=0, y=0)

loginframe = Frame(window, bg="white")
loginframe.place(x=400, y=150)

logoImage= PhotoImage(file="logo.png")
logoLabel = Label(loginframe, image=logoImage)
logoLabel.grid(row=0, column=0, columnspan=2, pady=10)

usernameimage = PhotoImage(file="user.png")
usernameLabel = Label(loginframe, image=usernameimage,text="Username", compound=LEFT, font=("times new roman", 10, "bold"), bg="white", fg="gray")
usernameLabel.grid(row=1, column=0, padx=10, pady=10)

usernameEntry = Entry(loginframe, font=("times new roman", 15), bg="lightgray", bd=5)
usernameEntry.grid(row=1, column=1, padx=10, pady=10)


passwordimage = PhotoImage(file="pass.png")
passwordLabel = Label(loginframe, image=passwordimage,text="Password", compound=LEFT, font=("times new roman", 10, "bold"), bg="white", fg="gray")
passwordLabel.grid(row=2, column=0, padx=10, pady=10)

passwordEntry = Entry(loginframe, font=("times new roman", 15), bg="lightgray", bd=5, show="*")
passwordEntry.grid(row=2, column=1, padx=10, pady=10)

loginButton = Button(loginframe, text="Login", font=("times new roman", 15), bg="#2a34a5", fg="white", bd=0, width=15, cursor="hand2", command=login)
loginButton.grid(row=3, column=0, columnspan=2, pady=20)

window.mainloop()