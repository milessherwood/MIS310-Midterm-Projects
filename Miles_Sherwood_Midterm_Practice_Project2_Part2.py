# MIS 310 Practice Midterm
# Project 2 - Part 2
# Refined CCSU Mobile App

from tkinter import *
from PIL import ImageTk, Image
import pandas as pd

window = Tk()
window.title("CCSU Mobile App")
window.geometry("850x750")
window.resizable(0, 0)
window.configure(bg="#9bbce0")

img = Image.open("logo1.PNG")

try:
    img = img.resize((100, 100), Image.Resampling.LANCZOS)
except AttributeError:
    img = img.resize((100, 100), Image.ANTIALIAS)

# Make white pixels transparent, following the supplied starter example.
img = img.convert("RGBA")
pixels = img.getdata()
new_pixels = []

for pixel in pixels:
    if pixel[:3] == (255, 255, 255):
        new_pixels.append((255, 255, 255, 0))
    else:
        new_pixels.append(pixel)

img.putdata(new_pixels)
logo = ImageTk.PhotoImage(img)

logo_label = Label(window, image=logo, bg="#9bbce0")
logo_label.place(x=10, y=10)

data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")

output_label = Label(
    window,
    text="",
    justify="left",
    bg="#9bbce0",
    anchor="nw",
    font=("Arial", 10)
)
output_label.place(x=165, y=210)

def calendar():
    df = pd.DataFrame(data, columns=["CalendarDate"])
    selected_rows = df[~df["CalendarDate"].isnull()]
    output_label.config(text=selected_rows.to_string(index=False))

def buildings():
    df = pd.DataFrame(data, columns=["Buildings"])
    selected_rows = df[~df["Buildings"].isnull()]
    output_label.config(text=selected_rows.to_string(index=False))

def faculty():
    df = pd.DataFrame(data, columns=["FacultyName"])
    selected_rows = df[~df["FacultyName"].isnull()]
    output_label.config(text=selected_rows.to_string(index=False))

def school_business():
    business_text = (
        "School of Business Departments:\n"
        "- Accounting\n"
        "- Finance\n"
        "- Management & Organization\n"
        "- Marketing\n"
        "- Management Information Systems (MIS)\n"
        "- Business Analytics"
    )
    output_label.config(text=business_text)

def mis_department():
    mis_text = (
        "MIS Department Core Courses:\n"
        "- Intro to MIS\n"
        "- Database Management\n"
        "- Systems Analysis & Design\n"
        "- Business Analytics / Data Visualization\n"
        "- Networks & Information Security\n"
        "- Project Management\n"
        "- Python for Business Applications"
    )
    output_label.config(text=mis_text)

button1 = Button(window, text="Calendar", command=calendar, bg="#003da5", fg="white")
button1.place(x=90, y=125)

button2 = Button(window, text="Buildings", command=buildings, bg="#003da5", fg="white")
button2.place(x=225, y=125)

button3 = Button(window, text="Faculty", command=faculty, bg="#003da5", fg="white")
button3.place(x=360, y=125)

button4 = Button(window, text="School of Business", command=school_business, bg="#003da5", fg="white")
button4.place(x=105, y=165)

button5 = Button(window, text="MIS Department", command=mis_department, bg="#003da5", fg="white")
button5.place(x=330, y=165)

window.mainloop()
