import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Button")

def btn1_event():
    # After clicking the button then change the label text with button text
    label1.configure(text=button1.cget("text"))

button1 = ctk.CTkButton(root, text="My Button 1", command=btn1_event)
button1.pack(pady=30)

label1 = ctk.CTkLabel(root, text="My label")
label1.pack(pady=20)

root.mainloop()