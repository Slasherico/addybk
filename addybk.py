import tkinter as tk
from tkinter import messagebox

def add_item():
    name = name_entry.get()
    address = address_entry.get()
    mobile = mobile_entry.get()
    email = email_entry.get()
    birthday = birthday_entry.get()

    if name == "":
        messagebox.showerror("Error", "Name is required")
        return

    item = f"{name} | {address} | {mobile} | {email} | {birthday}"
    big_box.insert("end", item)
    clear_form()

def delete_item():
    if not big_box.curselection():
        messagebox.showerror("Error", "No item selected")
        return
    if messagebox.askokcancel("Warning", "Delete this item?"):
        big_box.delete(big_box.curselection())

def edit_item():
    if not big_box.curselection():
        messagebox.showerror("Error", "No item selected")
        return

    index = big_box.curselection()
    selected_item = big_box.get(index)
    parts = selected_item.split(" | ")
    if len(parts) == 5:
        name_entry.delete(0, "end")
        name_entry.insert(0, parts[0])
        address_entry.delete(0, "end")
        address_entry.insert(0, parts[1])
        mobile_entry.delete(0, "end")
        mobile_entry.insert(0, parts[2])
        email_entry.delete(0, "end")
        email_entry.insert(0, parts[3])
        birthday_entry.delete(0, "end")
        birthday_entry.insert(0, parts[4])
        big_box.delete(index)

def clear_form():
    name_entry.delete(0, "end")
    address_entry.delete(0, "end")
    mobile_entry.delete(0, "end")
    email_entry.delete(0, "end")
    birthday_entry.delete(0, "end")

def open_file():
    pass

def save_file():
    pass

window = tk.Tk()
window.title("Address Book 2")
window.geometry("475x550")

top_frame = tk.Frame(window)
top_frame.pack()

tk.Label(top_frame, text="Address Book", font=("Arial", 16, "bold")).pack(side="left")
tk.Button(top_frame, text="OPEN", fg="Blue", command=open_file).pack(side="right")

main_frame = tk.Frame(window)
main_frame.pack()

left_frame = tk.Frame(main_frame)
left_frame.pack(side="left")

tk.Label(left_frame, text="Contacts", font=("Arial", 12, "bold")).pack()

listbox_frame = tk.Frame(left_frame)
listbox_frame.pack()

scroll_bar = tk.Scrollbar(listbox_frame)
big_box = tk.Listbox(listbox_frame, width=35, height=25, font=("Arial", 10),
                     yscrollcommand=scroll_bar.set)
scroll_bar.pack(side="right", fill="y")
big_box.pack(side="left")

button_frame = tk.Frame(left_frame)
button_frame.pack()
tk.Button(button_frame, text="EDIT", fg="Orange", command=edit_item).pack(side="left")
tk.Button(button_frame, text="DELETE", fg="Red", command=delete_item).pack(side="left")

right_frame = tk.Frame(main_frame)
right_frame.pack(side="right")

fields = ["Name:", "Address:", "Mobile:", "Email:", "Birthday:"]
entries = []

for field in fields:
    row_frame = tk.Frame(right_frame)
    row_frame.pack()
    tk.Label(row_frame, text=field, width=8).pack(side="left")
    entry = tk.Entry(row_frame, width=25)
    entry.pack(side="right")
    entries.append(entry)

name_entry, address_entry, mobile_entry, email_entry, birthday_entry = entries

tk.Button(right_frame, text="Add/Update Contact", fg="Green", command=add_item).pack()

tk.Button(window, text="SAVE", fg="Gray", command=save_file).pack()

window.mainloop()
