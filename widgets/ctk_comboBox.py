import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Combo Box")

def colour_picker(choice):
    output_label.configure(text=choice, text_color=choice)

def colour_picker2():
    output_label.configure(text=my_combobox.get(), text_color=my_combobox.get())

def colour_picker_yellow():
    my_combobox.set("Yellow")
    output_label.configure(text=my_combobox.get(), text_color=my_combobox.get())

my_label = ctk.CTkLabel(root, text="Pick A Colour", font=("Helvetica", 18))
my_label.pack(pady=40)

colours = ["Red", "Green", "Blue"]
my_combobox = ctk.CTkComboBox(root, values=colours, 
                            #   command=colour_picker
                            height=50, 
                            width=200, 
                            font=("Helvetica", 18), 
                            dropdown_font=("Helvetica", 18), 
                            corner_radius= 50, 
                            border_width=5, 
                            border_color="red", 
                            button_color="red", 
                            button_hover_color="green", 
                            dropdown_hover_color="green", 
                            dropdown_fg_color="blue", 
                            dropdown_text_color="orange", 
                            text_color="silver", 
                            hover=True, 
                            justify="left", # right, center
                            state="normal", # disabled
                            )
my_combobox.pack(pady=10)

my_button = ctk.CTkButton(root, text="Pick a Colour", command=colour_picker2)
my_button.pack(pady=10)

yellow_button = ctk.CTkButton(root, text="Pick Yellow!", command=colour_picker_yellow)
yellow_button.pack(pady=10)

output_label = ctk.CTkLabel(root, text="", font=("Helvetica", 18))
output_label.pack(pady=10)




root.mainloop()