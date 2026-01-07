import tkinter as tk
from tkinter import messagebox
from employee import *

root = tk.Tk()
root.title("Employee Management System")
root.geometry("500x400")

tk.Label(root, text="Employee ID").pack()
emp_id_entry = tk.Entry(root)
emp_id_entry.pack()

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Position").pack()
position_entry = tk.Entry(root)
position_entry.pack()

tk.Label(root, text="Salary").pack()
salary_entry = tk.Entry(root)
salary_entry.pack()

def add():
    add_employee(
        int(emp_id_entry.get()),
        name_entry.get(),
        position_entry.get(),
        int(salary_entry.get())
    )
    messagebox.showinfo("Success", "Employee Added")

def remove():
    remove_employee(int(emp_id_entry.get()))
    messagebox.showinfo("Success", "Employee Removed")

def promote():
    promote_employee(int(emp_id_entry.get()), 5000)
    messagebox.showinfo("Success", "Employee Promoted")

def display():
    data = display_employees()
    text.delete("1.0", tk.END)
    for emp in data:
        text.insert(tk.END, f"{emp}\n")

tk.Button(root, text="Add Employee", command=add).pack(pady=5)
tk.Button(root, text="Remove Employee", command=remove).pack(pady=5)
tk.Button(root, text="Promote Employee", command=promote).pack(pady=5)
tk.Button(root, text="Display Employees", command=display).pack(pady=5)

text = tk.Text(root, height=8)
text.pack()

root.mainloop()
