import tkinter as tk 

# หน้าต่างแอพ
WindowApp = tk.Tk()
WindowApp.title("Menu Program")
WindowApp.geometry("380x300+570+250")
WindowApp.configure(background="#f5f4f1")


# เมนูเพิ่มเติมของ Zoom
MenuOption = tk.Menu(tearoff=False)
MenuOption.add_command(label="Zoom In")
MenuOption.add_command(label="Zoom Out")


# เมนูย่อยของ View
MenuItem_View = tk.Menu(tearoff=False)
MenuItem_View.add_cascade(label="Zoom", menu =MenuOption)
MenuItem_View.add_command(label="Status")


# เมนูย่อยของ File
MenuItem_File = tk.Menu(tearoff=False)
MenuItem_File.add_command(label="New")
MenuItem_File.add_command(label="Open")
MenuItem_File.add_separator()
MenuItem_File.add_command(label="Print")
MenuItem_File.add_separator()
MenuItem_File.add_command(label="Exit")


# เมนูย่อยของ Edit
MenuItem_Edit = tk.Menu(tearoff=False)
MenuItem_Edit.add_command(label="Undo")
MenuItem_Edit.add_separator()
MenuItem_Edit.add_command(label="Copy")
MenuItem_Edit.add_command(label="Paste")


# เมนูหลัก
Menu = tk.Menu(tearoff=False)
WindowApp.config(menu=Menu)
Menu.add_cascade(label="File", menu=MenuItem_File)
Menu.add_cascade(label="Edit", menu=MenuItem_Edit)
Menu.add_cascade(label="View", menu=MenuItem_View)


WindowApp.mainloop()
