import sqlite3
import tkinter as tk
from tkinter import ttk

conn = sqlite3.connect("books.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS books (
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
author TEXT,
year TEXT
)
""")
conn.commit()

def add():
    cur.execute("INSERT INTO books VALUES(NULL,?,?,?)",
                (e1.get(), e2.get(), e3.get()))
    conn.commit()
    show()

def show():
    for i in tree.get_children():
        tree.delete(i)
    cur.execute("SELECT * FROM books")
    for row in cur.fetchall():
        tree.insert("", tk.END, values=row)

def search():
    for i in tree.get_children():
        tree.delete(i)
    cur.execute("SELECT * FROM books WHERE title LIKE ?",
                ('%' + e1.get() + '%',))
    for row in cur.fetchall():
        tree.insert("", tk.END, values=row)

def delete():
    selected = tree.selection()
    if selected:
        id = tree.item(selected[0])["values"][0]
        cur.execute("DELETE FROM books WHERE id=?", (id,))
        conn.commit()
        show()

def update():
    selected = tree.selection()
    if selected:
        id = tree.item(selected[0])["values"][0]
        cur.execute("UPDATE books SET title=?, author=?, year=? WHERE id=?",
                    (e1.get(), e2.get(), e3.get(), id))
        conn.commit()
        show()

def click(event):
    selected = tree.selection()
    if selected:
        values = tree.item(selected[0])["values"]
        e1.delete(0, tk.END)
        e1.insert(0, values[1])
        e2.delete(0, tk.END)
        e2.insert(0, values[2])
        e3.delete(0, tk.END)
        e3.insert(0, values[3])

root = tk.Tk()
root.title("Книги")

tk.Label(root, text="Название").grid(row=0, column=0)
tk.Label(root, text="Автор").grid(row=1, column=0)
tk.Label(root, text="Год").grid(row=2, column=0)

e1 = tk.Entry(root)
e2 = tk.Entry(root)
e3 = tk.Entry(root)

e1.grid(row=0, column=1)
e2.grid(row=1, column=1)
e3.grid(row=2, column=1)

tk.Button(root, text="Добавить", command=add).grid(row=0, column=2)
tk.Button(root, text="Показать", command=show).grid(row=1, column=2)
tk.Button(root, text="Найти", command=search).grid(row=2, column=2)
tk.Button(root, text="Изменить", command=update).grid(row=3, column=2)
tk.Button(root, text="Удалить", command=delete).grid(row=4, column=2)

tree = ttk.Treeview(root, columns=("id","title","author","year"), show="headings")
tree.heading("id", text="ID")
tree.heading("title", text="Название")
tree.heading("author", text="Автор")
tree.heading("year", text="Год")

tree.grid(row=3, column=0, columnspan=2)
tree.bind("<ButtonRelease-1>", click)

show()

root.mainloop()

conn.close()

#CRUD — ну это как основных операций    сreate - создать     read - читать     update - обновить   а    delete это удалить

#декомпозиция — это разделение большой задачи на маленьких и более простых задач.

#это команда pwd

#localhost — типо как проверять сайты и программы на своём компьютере