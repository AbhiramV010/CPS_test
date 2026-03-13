import tkinter
import customtkinter as ckt
import time
x=0
def buttonclick():
    global x  
    x += 1  


ckt.set_appearance_mode("light")
ckt.set_default_color_theme("blue")

app = ckt.CTk()
app.after(3000, lambda: app.destroy()) 
app.geometry("720x480")
app.title("Click Test - Abhiram")

title = ckt.CTkLabel(app, text="Click the button as fast as you can... ")
title.pack(padx=10, pady=10)

click = ckt.CTkButton(app, text="Click Here!", command = buttonclick)
click.pack(padx=10, pady=10)
leave = ckt.CTkButton(app, text="Exit",command=app.destroy)
click.pack(padx=10, pady=10)

if click:
    buttonclick()
elif leave:
    app.destroy()
    
app.mainloop()
score=x/3

print("Good work on the test...")

time.sleep(1)

print(f"Your CPS Score is... {score}")
time.sleep(2)