import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Entry")

def submit():
    my_label.configure(text=f"Hello {my_entry.get()}")
    my_entry.configure(state="disabled")

def clear():
    my_entry.configure(state="normal")
    my_entry.delete(0, ctk.END)

my_label = ctk.CTkLabel(root, text="", font=("Helvetica", 24))
my_label.pack(pady=40)

my_entry = ctk.CTkEntry(root, 
                        placeholder_text="Enter Your Name",
                        height=50,
                        width=200, 
                        font=("Helvetica", 18), 
                        corner_radius=50, 
                        text_color="green", 
                        placeholder_text_color="darkblue", 
                        fg_color=("blue","lightblue"), # outer, inner
                        state="normal" # normal, disabled
                        )
my_entry.pack(pady=20)

my_button = ctk.CTkButton(root, text="Submit", command=submit)
my_button.pack(pady=10)

clear_button = ctk.CTkButton(root, text="Clear", command=clear)
clear_button.pack(pady=10)

root.mainloop()