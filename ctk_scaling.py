import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("themes/custom-red.json") # blue (default), dark-blue, green

# Turn off Scaling
# ctk.deactivate_automatic_dpi_awareness()
# Scale Window
ctk.set_window_scaling(0.5) # float_value
# Scale Widget
ctk.set_widget_scaling(0.5) # float_value

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Scaling")

mode="dark"

def change_theme():
    global mode
    if mode=="dark":
        ctk.set_appearance_mode("light")
        mode="light"
        # clear text box
        my_text.delete(0.0, 'end')
        my_text.insert('end', "This is Light Mode...")
    else:
        ctk.set_appearance_mode("dark")
        mode="dark"
        # clear text box
        my_text.delete(0.0, 'end')
        my_text.insert('end', "This is Dark Mode...")

def change_color(choice):
    ctk.set_default_color_theme(choice)

my_text = ctk.CTkTextbox(root, width=400, height=200)
my_text.pack(pady=30)

my_button = ctk.CTkButton(root, text="Change Light/Dark", command=change_theme)
my_button.pack(pady=20)


colors=["blue", "dark-blue", "green"]
my_option = ctk.CTkOptionMenu(root, values=colors, command=change_color)
my_option.pack(pady=20)

my_progress = ctk.CTkProgressBar(root, orientation="horizontal")
my_progress.pack(pady=20)


root.mainloop()