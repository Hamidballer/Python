import tinker as tk 
from datetime import date 

root = tk.Tk()
root.title("Getting started with Widgets")
root.geometry("400x300 ")

lbl = tk.Label(root, tex= "Hey there", fg=white,bg="#072F5F",height=1,width=300)

name_lbl = tk.Label(root,text="Full Name",bg="#3885D3")
name_entry = tk.Entry(root)

def display():
    name = name_entry.get()
    global message
    message = ("Welcome to the Aplication \nToday date is: ")
    greet = "Hello " + name + "\n"
    text_box.insert(tk.END, greet)
    text_box.insert(tk.END, message)
    text_box.insert(tk.END, date.today())

# Add a Text Widget to display information/messages
text_box = tk.Text(root, height=3)

# Add button and give value of command as name of the function
btn = tk.Button(root, text="Begin", command=display, height=1, bg="#1261A0", fg='white')

# Organize all the widgets in the window
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

# Start the GUI event loop
root.mainloop()
