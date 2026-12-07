# MIS 310 Practice Midterm
# Project 1 - Employee Record System

import tkinter as tk
from tkinter import messagebox

employees = []

def validate_input():
    name = name_entry.get().strip()
    department = department_var.get()

    if name == "":
        messagebox.showinfo("Missing Information", "Please enter an employee name.")
        return False

    if department == "Select Department":
        messagebox.showinfo("Missing Information", "Please select a department.")
        return False

    return True

def clear_fields():
    name_entry.delete(0, tk.END)
    department_var.set("Select Department")
    full_time_var.set(False)

def display_employees():
    employee_list.delete(0, tk.END)

    for employee in employees:
        employee_list.insert(
            tk.END,
            employee["name"] + " | " +
            employee["department"] + " | " +
            employee["status"]
        )

def add_employee():
    if validate_input():
        name = name_entry.get().strip()
        department = department_var.get()

        if full_time_var.get():
            status = "Full-Time"
        else:
            status = "Part-Time"

        employee = {
            "name": name,
            "department": department,
            "status": status
        }

        employees.append(employee)
        display_employees()
        clear_fields()

def select_employee(event=None):
    selected = employee_list.curselection()

    if selected:
        index = selected[0]
        employee = employees[index]

        name_entry.delete(0, tk.END)
        name_entry.insert(0, employee["name"])
        department_var.set(employee["department"])

        if employee["status"] == "Full-Time":
            full_time_var.set(True)
        else:
            full_time_var.set(False)

def edit_employee():
    selected = employee_list.curselection()

    if not selected:
        messagebox.showinfo("No Selection", "Please select an employee to edit.")
        return

    if validate_input():
        index = selected[0]

        employees[index]["name"] = name_entry.get().strip()
        employees[index]["department"] = department_var.get()

        if full_time_var.get():
            employees[index]["status"] = "Full-Time"
        else:
            employees[index]["status"] = "Part-Time"

        display_employees()
        clear_fields()

def close_application():
    window.destroy()


window = tk.Tk()
window.title("Employee Record System")
window.geometry("600x500")

title_label = tk.Label(
    window,
    text="EMPLOYEE RECORD SYSTEM",
    font=("Arial", 16, "bold"),
    relief="ridge",
    borderwidth=2,
    padx=10,
    pady=8
)
title_label.pack(pady=12)

form_frame = tk.Frame(window)
form_frame.pack(padx=15, pady=5)

tk.Label(
    form_frame,
    text="Employee Name:",
    relief="solid",
    borderwidth=1,
    padx=5,
    pady=4
).grid(row=0, column=0, padx=8, pady=8, sticky="e")

name_entry = tk.Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, padx=8, pady=8)

tk.Label(
    form_frame,
    text="Department:",
    relief="solid",
    borderwidth=1,
    padx=5,
    pady=4
).grid(row=1, column=0, padx=8, pady=8, sticky="e")

departments = [
    "Human Resources",
    "Finance",
    "Information Technology",
    "Marketing",
    "Operations"
]

department_var = tk.StringVar(value="Select Department")
department_menu = tk.OptionMenu(form_frame, department_var, *departments)
department_menu.grid(row=1, column=1, padx=8, pady=8, sticky="w")

tk.Label(
    form_frame,
    text="Employment Status:",
    relief="solid",
    borderwidth=1,
    padx=5,
    pady=4
).grid(row=2, column=0, padx=8, pady=8, sticky="e")

full_time_var = tk.BooleanVar()
status_check = tk.Checkbutton(
    form_frame,
    text="Full-Time (unchecked = Part-Time)",
    variable=full_time_var
)
status_check.grid(row=2, column=1, padx=8, pady=8, sticky="w")

button_frame = tk.Frame(window)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Employee",
    command=add_employee
).pack(side="left", padx=8)

tk.Button(
    button_frame,
    text="Edit Employee",
    command=edit_employee
).pack(side="left", padx=8)

tk.Label(
    window,
    text="Employee Record Display",
    font=("Arial", 12, "bold"),
    relief="solid",
    borderwidth=1,
    padx=8,
    pady=4
).pack(pady=(10, 5))

list_frame = tk.Frame(window)
list_frame.pack(padx=15, pady=5)

employee_list = tk.Listbox(
    list_frame,
    width=65,
    height=10,
    exportselection=False
)
employee_list.pack(side="left")

scrollbar = tk.Scrollbar(
    list_frame,
    orient="vertical",
    command=employee_list.yview
)
scrollbar.pack(side="right", fill="y")

employee_list.config(yscrollcommand=scrollbar.set)
employee_list.bind("<<ListboxSelect>>", select_employee)

tk.Button(
    window,
    text="Quit",
    command=close_application
).pack(pady=15)

window.mainloop()
