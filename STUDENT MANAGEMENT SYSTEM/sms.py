from tkinter import *
from tkinter import ttk, messagebox, filedialog
import time
import csv
import ttkthemes
import pymysql


con = None
mycursor = None
date = ""
currenttime = ""


def refresh_student_table():
    if mycursor is None:
        return

    mycursor.execute("SELECT * FROM student ORDER BY id")
    fetched_data = mycursor.fetchall()
    studentTable.delete(*studentTable.get_children())

    for data in fetched_data:
        studentTable.insert("", END, values=data)


def require_database():
    if con is None or mycursor is None:
        messagebox.showerror("Error", "Please connect to database first!")
        return False
    return True


def update_student():
    if not require_database():
        return

    index = studentTable.focus()

    if index == "":
        messagebox.showerror("Error", "Please select a student to update")
        return

    content = studentTable.item(index)
    listdata = content["values"]

    if not listdata:
        messagebox.showerror("Error", "Please select a valid student")
        return

    update_window = Toplevel(root)
    update_window.title("Update Student")
    update_window.grab_set()
    update_window.resizable(False, False)

    Label(update_window, text="Id", font=("times new roman", 20, "bold")).grid(row=0, column=0, padx=30, pady=15, sticky=W)
    idEntry = Entry(update_window, font=("roman", 15, "bold"), width=24)
    idEntry.grid(row=0, column=1, pady=15, padx=10)
    idEntry.insert(0, listdata[0])
    idEntry.config(state="readonly")

    Label(update_window, text="Name", font=("times new roman", 20, "bold")).grid(row=1, column=0, padx=30, pady=15, sticky=W)
    nameEntry = Entry(update_window, font=("roman", 15, "bold"), width=24)
    nameEntry.grid(row=1, column=1, pady=15, padx=10)
    nameEntry.insert(0, listdata[1])

    Label(update_window, text="Phone", font=("times new roman", 20, "bold")).grid(row=2, column=0, padx=30, pady=15, sticky=W)
    phoneEntry = Entry(update_window, font=("roman", 15, "bold"), width=24)
    phoneEntry.grid(row=2, column=1, pady=15, padx=10)
    phoneEntry.insert(0, listdata[2])

    Label(update_window, text="Email", font=("times new roman", 20, "bold")).grid(row=3, column=0, padx=30, pady=15, sticky=W)
    emailEntry = Entry(update_window, font=("roman", 15, "bold"), width=24)
    emailEntry.grid(row=3, column=1, pady=15, padx=10)
    emailEntry.insert(0, listdata[3])

    Label(update_window, text="Address", font=("times new roman", 20, "bold")).grid(row=4, column=0, padx=30, pady=15, sticky=W)
    addressEntry = Entry(update_window, font=("roman", 15, "bold"), width=24)
    addressEntry.grid(row=4, column=1, pady=15, padx=10)
    addressEntry.insert(0, listdata[4])

    Label(update_window, text="Gender", font=("times new roman", 20, "bold")).grid(row=5, column=0, padx=30, pady=15, sticky=W)
    genderEntry = Entry(update_window, font=("roman", 15, "bold"), width=24)
    genderEntry.grid(row=5, column=1, pady=15, padx=10)
    genderEntry.insert(0, listdata[5])

    Label(update_window, text="D.O.B", font=("times new roman", 20, "bold")).grid(row=6, column=0, padx=30, pady=15, sticky=W)
    dobEntry = Entry(update_window, font=("roman", 15, "bold"), width=24)
    dobEntry.grid(row=6, column=1, pady=15, padx=10)
    dobEntry.insert(0, listdata[6])

    def update_data():
        if (
            nameEntry.get() == ""
            or phoneEntry.get() == ""
            or emailEntry.get() == ""
            or addressEntry.get() == ""
            or genderEntry.get() == ""
            or dobEntry.get() == ""
        ):
            messagebox.showerror("Error", "All fields are required", parent=update_window)
            return

        currentdate = time.strftime("%d-%m-%Y")
        current_time = time.strftime("%H:%M:%S")

        query = """
            UPDATE student
            SET name=%s, mobile=%s, email=%s, address=%s,
                gender=%s, dob=%s, date=%s, time=%s
            WHERE id=%s
        """

        try:
            mycursor.execute(
                query,
                (
                    nameEntry.get(),
                    phoneEntry.get(),
                    emailEntry.get(),
                    addressEntry.get(),
                    genderEntry.get(),
                    dobEntry.get(),
                    currentdate,
                    current_time,
                    idEntry.get(),
                ),
            )
            con.commit()
            refresh_student_table()
            messagebox.showinfo("Success", f"Id {idEntry.get()} updated successfully", parent=update_window)
            update_window.destroy()
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=update_window)

    ttk.Button(update_window, text="UPDATE STUDENT", command=update_data).grid(row=7, columnspan=2, pady=15)


def show_student():
    if not require_database():
        return

    try:
        refresh_student_table()
    except Exception as e:
        messagebox.showerror("Error", str(e))


def delete_student():
    if not require_database():
        return

    indexing = studentTable.focus()

    if indexing == "":
        messagebox.showerror("Error", "Please select a student to delete")
        return

    content = studentTable.item(indexing)
    values = content["values"]

    if not values:
        messagebox.showerror("Error", "Please select a valid student")
        return

    content_id = values[0]
    confirm = messagebox.askyesno("Confirm Delete", f"Delete student id {content_id}?")

    if not confirm:
        return

    try:
        query = "DELETE FROM student WHERE id=%s"
        mycursor.execute(query, (content_id,))
        con.commit()
        refresh_student_table()
        messagebox.showinfo("Deleted", f"{content_id} is deleted successfully")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def export_data():
    if not require_database():
        return

    try:
        refresh_student_table()
        rows = []

        for item in studentTable.get_children():
            rows.append(studentTable.item(item)["values"])

        if len(rows) == 0:
            messagebox.showerror("Error", "No student data available to export")
            return

        filename = filedialog.asksaveasfilename(
            title="Save student data",
            defaultextension=".csv",
            filetypes=(("CSV files", "*.csv"), ("All files", "*.*")),
            initialfile="student_data.csv",
        )

        if filename == "":
            return

        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(columns)
            writer.writerows(rows)

        messagebox.showinfo("Success", f"Data exported successfully:\n{filename}")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def exit_app():
    confirm = messagebox.askyesno("Confirm Exit", "Do you really want to exit?")

    if confirm:
        root.destroy()


def search_student():
    if not require_database():
        return

    def search_data():
        query = """
            SELECT * FROM student
            WHERE id=%s OR name=%s OR mobile=%s OR email=%s
               OR address=%s OR gender=%s OR dob=%s
        """

        try:
            mycursor.execute(
                query,
                (
                    idEntry.get(),
                    nameEntry.get(),
                    phoneEntry.get(),
                    emailEntry.get(),
                    addressEntry.get(),
                    genderEntry.get(),
                    dobEntry.get(),
                ),
            )
            studentTable.delete(*studentTable.get_children())
            fetched_data = mycursor.fetchall()

            for data in fetched_data:
                studentTable.insert("", END, values=data)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=search_window)

    search_window = Toplevel(root)
    search_window.title("Search Student")
    search_window.grab_set()
    search_window.resizable(False, False)

    Label(search_window, text="Id", font=("times new roman", 20, "bold")).grid(row=0, column=0, padx=30, pady=15, sticky=W)
    idEntry = Entry(search_window, font=("roman", 15, "bold"), width=24)
    idEntry.grid(row=0, column=1, pady=15, padx=10)

    Label(search_window, text="Name", font=("times new roman", 20, "bold")).grid(row=1, column=0, padx=30, pady=15, sticky=W)
    nameEntry = Entry(search_window, font=("roman", 15, "bold"), width=24)
    nameEntry.grid(row=1, column=1, pady=15, padx=10)

    Label(search_window, text="Phone", font=("times new roman", 20, "bold")).grid(row=2, column=0, padx=30, pady=15, sticky=W)
    phoneEntry = Entry(search_window, font=("roman", 15, "bold"), width=24)
    phoneEntry.grid(row=2, column=1, pady=15, padx=10)

    Label(search_window, text="Email", font=("times new roman", 20, "bold")).grid(row=3, column=0, padx=30, pady=15, sticky=W)
    emailEntry = Entry(search_window, font=("roman", 15, "bold"), width=24)
    emailEntry.grid(row=3, column=1, pady=15, padx=10)

    Label(search_window, text="Address", font=("times new roman", 20, "bold")).grid(row=4, column=0, padx=30, pady=15, sticky=W)
    addressEntry = Entry(search_window, font=("roman", 15, "bold"), width=24)
    addressEntry.grid(row=4, column=1, pady=15, padx=10)

    Label(search_window, text="Gender", font=("times new roman", 20, "bold")).grid(row=5, column=0, padx=30, pady=15, sticky=W)
    genderEntry = Entry(search_window, font=("roman", 15, "bold"), width=24)
    genderEntry.grid(row=5, column=1, pady=15, padx=10)

    Label(search_window, text="D.O.B", font=("times new roman", 20, "bold")).grid(row=6, column=0, padx=30, pady=15, sticky=W)
    dobEntry = Entry(search_window, font=("roman", 15, "bold"), width=24)
    dobEntry.grid(row=6, column=1, pady=15, padx=10)

    ttk.Button(search_window, text="SEARCH STUDENT", command=search_data).grid(row=7, columnspan=2, pady=15)


def add_student():
    if not require_database():
        return

    def add_data():
        if (
            idEntry.get() == ""
            or nameEntry.get() == ""
            or phoneEntry.get() == ""
            or emailEntry.get() == ""
            or addressEntry.get() == ""
            or genderEntry.get() == ""
            or dobEntry.get() == ""
        ):
            messagebox.showerror("Error", "All fields required", parent=add_window)
            return

        currentdate = time.strftime("%d-%m-%Y")
        current_time = time.strftime("%H:%M:%S")

        try:
            query = """
                INSERT INTO student
                (id, name, mobile, email, address, gender, dob, date, time)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            mycursor.execute(
                query,
                (
                    idEntry.get(),
                    nameEntry.get(),
                    phoneEntry.get(),
                    emailEntry.get(),
                    addressEntry.get(),
                    genderEntry.get(),
                    dobEntry.get(),
                    currentdate,
                    current_time,
                ),
            )
            con.commit()
            refresh_student_table()

            result = messagebox.askyesno(
                "Confirm",
                "Data added successfully. Do you want to clear the form?",
                parent=add_window,
            )

            if result:
                idEntry.delete(0, END)
                nameEntry.delete(0, END)
                phoneEntry.delete(0, END)
                emailEntry.delete(0, END)
                addressEntry.delete(0, END)
                genderEntry.delete(0, END)
                dobEntry.delete(0, END)
        except pymysql.err.IntegrityError:
            messagebox.showerror("Error", "Id cannot be repeated", parent=add_window)
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=add_window)

    add_window = Toplevel(root)
    add_window.title("Add Student")
    add_window.grab_set()
    add_window.resizable(False, False)

    Label(add_window, text="Id", font=("times new roman", 20, "bold")).grid(row=0, column=0, padx=30, pady=15, sticky=W)
    idEntry = Entry(add_window, font=("roman", 15, "bold"), width=24)
    idEntry.grid(row=0, column=1, pady=15, padx=10)

    Label(add_window, text="Name", font=("times new roman", 20, "bold")).grid(row=1, column=0, padx=30, pady=15, sticky=W)
    nameEntry = Entry(add_window, font=("roman", 15, "bold"), width=24)
    nameEntry.grid(row=1, column=1, pady=15, padx=10)

    Label(add_window, text="Phone", font=("times new roman", 20, "bold")).grid(row=2, column=0, padx=30, pady=15, sticky=W)
    phoneEntry = Entry(add_window, font=("roman", 15, "bold"), width=24)
    phoneEntry.grid(row=2, column=1, pady=15, padx=10)

    Label(add_window, text="Email", font=("times new roman", 20, "bold")).grid(row=3, column=0, padx=30, pady=15, sticky=W)
    emailEntry = Entry(add_window, font=("roman", 15, "bold"), width=24)
    emailEntry.grid(row=3, column=1, pady=15, padx=10)

    Label(add_window, text="Address", font=("times new roman", 20, "bold")).grid(row=4, column=0, padx=30, pady=15, sticky=W)
    addressEntry = Entry(add_window, font=("roman", 15, "bold"), width=24)
    addressEntry.grid(row=4, column=1, pady=15, padx=10)

    Label(add_window, text="Gender", font=("times new roman", 20, "bold")).grid(row=5, column=0, padx=30, pady=15, sticky=W)
    genderEntry = Entry(add_window, font=("roman", 15, "bold"), width=24)
    genderEntry.grid(row=5, column=1, pady=15, padx=10)

    Label(add_window, text="D.O.B", font=("times new roman", 20, "bold")).grid(row=6, column=0, padx=30, pady=15, sticky=W)
    dobEntry = Entry(add_window, font=("roman", 15, "bold"), width=24)
    dobEntry.grid(row=6, column=1, pady=15, padx=10)

    ttk.Button(add_window, text="ADD STUDENT", command=add_data).grid(row=7, columnspan=2, pady=15)


def connect_database():
    def connect():
        global con, mycursor

        try:
            con = pymysql.connect(
                host=hostEntry.get(),
                user=usernameEntry.get(),
                password=passwordEntry.get(),
            )

            mycursor = con.cursor()
            mycursor.execute("CREATE DATABASE IF NOT EXISTS studentmanagementsystem")
            mycursor.execute("USE studentmanagementsystem")
            mycursor.execute(
                """
                CREATE TABLE IF NOT EXISTS student(
                    id INT PRIMARY KEY,
                    name VARCHAR(50),
                    mobile VARCHAR(20),
                    email VARCHAR(100),
                    address VARCHAR(200),
                    gender VARCHAR(20),
                    dob VARCHAR(30),
                    date VARCHAR(30),
                    time VARCHAR(30)
                )
                """
            )

            messagebox.showinfo("Success", "Database connected successfully!", parent=connectwindow)
            addstudentButton.config(state=NORMAL)
            searchstudentButton.config(state=NORMAL)
            updatestudentButton.config(state=NORMAL)
            showstudentButton.config(state=NORMAL)
            exportstudentButton.config(state=NORMAL)
            deletestudentButton.config(state=NORMAL)

            refresh_student_table()
            connectwindow.destroy()

        except Exception as e:
            messagebox.showerror("Database Error", str(e), parent=connectwindow)

    connectwindow = Toplevel(root)
    connectwindow.grab_set()
    connectwindow.geometry("470x250+730+230")
    connectwindow.title("Connect to Database")
    connectwindow.resizable(False, False)

    Label(connectwindow, text="Host Name", font=("times new roman", 20, "bold")).grid(row=0, column=0, padx=20, pady=10)
    hostEntry = Entry(connectwindow, font=("roman", 15, "bold"), bd=2)
    hostEntry.grid(row=0, column=1)
    hostEntry.insert(0, "localhost")

    Label(connectwindow, text="User Name", font=("times new roman", 20, "bold")).grid(row=1, column=0, padx=20, pady=10)
    usernameEntry = Entry(connectwindow, font=("roman", 15, "bold"), bd=2)
    usernameEntry.grid(row=1, column=1)
    usernameEntry.insert(0, "root")

    Label(connectwindow, text="Password", font=("times new roman", 20, "bold")).grid(row=2, column=0, padx=20, pady=10)
    passwordEntry = Entry(connectwindow, font=("roman", 15, "bold"), bd=2, show="*")
    passwordEntry.grid(row=2, column=1)

    ttk.Button(connectwindow, text="Connect", command=connect).grid(row=3, columnspan=2, pady=20)


count = 0
text = ""
s = "Student Management System"


def slider():
    global count, text

    if count == len(s):
        count = 0
        text = ""

    text += s[count]
    sliderLabel.config(text=text)
    count += 1
    sliderLabel.after(150, slider)


def clock():
    global date, currenttime

    date = time.strftime("%d-%m-%Y")
    currenttime = time.strftime("%H:%M:%S")

    datetimeLabel.config(text=f"Date: {date}\nTime: {currenttime}")
    datetimeLabel.after(1000, clock)


root = ttkthemes.ThemedTk()
root.set_theme("breeze")
root.geometry("1280x720+0+0")
root.title("Student Management System")

datetimeLabel = Label(root, font=("times new roman", 18, "bold"))
datetimeLabel.place(x=10, y=10)
clock()

sliderLabel = Label(root, font=("times new roman", 30, "bold"))
sliderLabel.place(x=400, y=0)
slider()

Button(
    root,
    text="Connect to Database",
    font=("times new roman", 15),
    bg="#2a34a5",
    fg="white",
    bd=0,
    width=20,
    cursor="hand2",
    command=connect_database,
).place(x=1000, y=0)

leftframe = Frame(root)
leftframe.place(x=50, y=80, width=300, height=600)

try:
    log_image = PhotoImage(file="student.png")
    log_Label = Label(leftframe, image=log_image)
    log_Label.grid(row=0, column=0)
except Exception:
    log_Label = Label(leftframe, text="Student", font=("times new roman", 24, "bold"))
    log_Label.grid(row=0, column=0)

addstudentButton = ttk.Button(leftframe, text="Add Student", width=20, command=add_student, state=DISABLED)
addstudentButton.grid(row=1, column=0, pady=20)

searchstudentButton = ttk.Button(leftframe, text="Search Student", width=20, command=search_student, state=DISABLED)
searchstudentButton.grid(row=2, column=0, pady=20)

deletestudentButton = ttk.Button(leftframe, text="Delete Student", width=20, command=delete_student, state=DISABLED)
deletestudentButton.grid(row=3, column=0, pady=20)

updatestudentButton = ttk.Button(leftframe, text="Update Student", width=20, state=DISABLED, command=update_student)
updatestudentButton.grid(row=4, column=0, pady=20)

showstudentButton = ttk.Button(leftframe, text="Show Student", width=20, command=show_student, state=DISABLED)
showstudentButton.grid(row=5, column=0, pady=20)

exportstudentButton = ttk.Button(leftframe, text="Export Data", width=20, command=export_data, state=DISABLED)
exportstudentButton.grid(row=6, column=0, pady=20)

exitButton = ttk.Button(leftframe, text="Exit", width=20, command=exit_app)
exitButton.grid(row=7, column=0, pady=20)

rightframe = Frame(root)
rightframe.place(x=400, y=80, width=850, height=550)

scrollbarX = Scrollbar(rightframe, orient=HORIZONTAL)
scrollbarY = Scrollbar(rightframe, orient=VERTICAL)

columns = (
    "Id",
    "Name",
    "Mobile No",
    "Email",
    "Address",
    "Gender",
    "DOB",
    "Add Date",
    "Add Time",
)

studentTable = ttk.Treeview(
    rightframe,
    columns=columns,
    show="headings",
    xscrollcommand=scrollbarX.set,
    yscrollcommand=scrollbarY.set,
)

scrollbarX.config(command=studentTable.xview)
scrollbarY.config(command=studentTable.yview)

scrollbarX.pack(side=BOTTOM, fill=X)
scrollbarY.pack(side=RIGHT, fill=Y)
studentTable.pack(fill=BOTH, expand=1)

for col in columns:
    studentTable.heading(col, text=col)
    studentTable.column(col, width=120, anchor=CENTER)

studentTable.column("Id", width=50, anchor=CENTER)
studentTable.column("Name", width=200, anchor=CENTER)
studentTable.column("Mobile No", width=200, anchor=CENTER)
studentTable.column("Email", width=200, anchor=CENTER)
studentTable.column("Address", width=200, anchor=CENTER)
studentTable.column("Gender", width=100, anchor=CENTER)
studentTable.column("DOB", width=100, anchor=CENTER)
studentTable.column("Add Date", width=100, anchor=CENTER)
studentTable.column("Add Time", width=100, anchor=CENTER)

style = ttk.Style()
style.configure("Treeview", rowheight=40, font=("arial", 15, "bold"), background="grey")

root.mainloop()