import sqlite3
import tkinter as tk
from tkinter import messagebox

conn = sqlite3.connect("users.db")
conn.execute("CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT UNIQUE, password TEXT)")
conn.commit()

root = tk.Tk()
root.title("Home Page")
root.geometry("350x250")

def open_register():
    win = tk.Toplevel(root)
    win.title("Registration Page")
    win.geometry("350x280")

    tk.Label(win, text="Registration", font=("Arial", 14, "bold")).pack(pady=10)

    tk.Label(win, text="Name:").pack()
    name_entry = tk.Entry(win)
    name_entry.pack()

    tk.Label(win, text="Email:").pack()
    email_entry = tk.Entry(win)
    email_entry.pack()

    tk.Label(win, text="Password:").pack()
    pass_entry = tk.Entry(win, show="*")
    pass_entry.pack()

    def submit_reg():
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        password = pass_entry.get().strip()
        if not name or not email or not password:
            messagebox.showwarning("Warning", "All fields are required!")
            return
        try:
            conn.execute("INSERT INTO users VALUES (?, ?, ?)", (name, email, password))
            conn.commit()
            messagebox.showinfo("Success", "Registration Successful!")
            win.destroy()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Email already exists!")

    tk.Button(win, text="Register", command=submit_reg).pack(pady=15)

def open_login():
    win = tk.Toplevel(root)
    win.title("Login Page")
    win.geometry("350x220")

    tk.Label(win, text="Login", font=("Arial", 14, "bold")).pack(pady=10)

    tk.Label(win, text="Email:").pack()
    email_entry = tk.Entry(win)
    email_entry.pack()

    tk.Label(win, text="Password:").pack()
    pass_entry = tk.Entry(win, show="*")
    pass_entry.pack()

    def submit_login():
        email = email_entry.get().strip()
        password = pass_entry.get().strip()
        cur = conn.execute("SELECT name FROM users WHERE email=? AND password=?", (email, password))
        row = cur.fetchone()
        if row:
            messagebox.showinfo("Welcome", f"Welcome {row[0]}! Login Successful.")
            win.destroy()
        else:
            messagebox.showerror("Failed", "Wrong Email or Password!")

    tk.Button(win, text="Login", command=submit_login).pack(pady=15)

tk.Label(root, text="Home Page", font=("Arial", 16, "bold")).pack(pady=25)
tk.Button(root, text="Registration", width=18, height=2, command=open_register).pack(pady=8)
tk.Button(root, text="Login", width=18, height=2, command=open_login).pack(pady=8)

root.mainloop()
