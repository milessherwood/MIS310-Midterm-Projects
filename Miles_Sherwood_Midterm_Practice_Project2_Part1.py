# MIS 310 Practice Midterm
# Project 2 - Part 1
# CCSU Mobile App

from tkinter import *
from PIL import ImageTk, Image
import pandas as pd

window = Tk()
window.title("CCSU Mobile App")
window.geometry("850x750")
window.resizable(0, 0)
window.configure(bg="light blue")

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

logo_label = Label(window, image=logo, bg="light blue")
logo_label.place(x=10, y=10)

data = pd.read_csv("CCSU_Fall_2026_Academic_Calendar.csv")

output_label = Label(
    window,
    text="",
    justify="left",
    bg="light blue",
    anchor="nw",
    font=("Courier New", 10)
)
output_label.place(x=80, y=170)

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

button1 = Button(window, text="Calendar", command=calendar, bg="light green")
button1.place(x=110, y=125)

button2 = Button(window, text="Buildings", command=buildings, bg="light green")
button2.place(x=245, y=125)

button3 = Button(window, text="Faculty", command=faculty, bg="light green")
button3.place(x=380, y=125)

window.mainloop()
