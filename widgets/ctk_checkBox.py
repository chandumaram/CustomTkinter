import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Check Box")

def game():
    if check_var.get() == "on":
        my_label.configure(text="You Like to Play!")
    else:
        my_label.configure(text="You Didn't Like to Play!")
    text_var.set("Awesome!!")

def clear_checkbox():
    my_checkbox.deselect()
    text_var.set("Would You Like To Play a Game?")

# Checkbox state
check_var = ctk.StringVar(value="off")
# Checkbox text
text_var = ctk.StringVar(value="Would You Like To Play a Game?")
my_checkbox = ctk.CTkCheckBox(root,
                            #   text="Would You Like To Play a Game?", 
                              variable=check_var, 
                              offvalue="off", 
                              onvalue="on", 
                              checkbox_width=30, 
                              checkbox_height=30, 
                              font=("helvetica", 18), 
                              fg_color="red", 
                              hover_color="green", 
                              text_color="red", 
                            #   corner_radius=10,
                            #   hover=False, 
                              textvariable=text_var
                              )
my_checkbox.pack(pady=40)

my_button = ctk.CTkButton(root, text="Submit", command=game)
my_button.pack(pady=20)

select_button = ctk.CTkButton(root, text="Select Checkbox", command=my_checkbox.select)
select_button.pack(pady=10)

deselect_button = ctk.CTkButton(root, text="De-Select Checkbox", command=clear_checkbox)
deselect_button.pack(pady=10)

toggle_button = ctk.CTkButton(root, text="Toggle Me", command=my_checkbox.toggle)
toggle_button.pack(pady=10)

my_label = ctk.CTkLabel(root, text='')
my_label.pack(pady=20)

root.mainloop()