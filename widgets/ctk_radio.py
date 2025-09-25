import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Radio Button")

def get_radio():
    radio_value = radio_var.get()
    if radio_value == "Yes":
        my_label2.configure(text="Of Course I Like Pizza!")
    elif radio_value == "No":
        my_label2.configure(text="What's Wrong With You?!")
    else:
        my_label2.configure(text="Please Make A Selection")

my_label = ctk.CTkLabel(root, text="Do You Like Pizza?!", font=("Helevtica", 18))
my_label.pack(pady=20)

radio_var = ctk.StringVar(value="")
# Radio Button 1
my_radio1 = ctk.CTkRadioButton(root, text="Yes I Do", value="Yes", variable=radio_var, 
                               radiobutton_height=30, 
                               radiobutton_width=30, 
                               corner_radius=2, 
                               border_width_unchecked=2, 
                               border_width_checked=5, 
                               border_color="red", 
                               hover_color="pink", 
                               fg_color="green", 
                               hover=True, 
                               text_color="red", 
                               font=("Helvetica", 18), 
                               state="normal", # disabled
                               text_color_disabled="green"
                               )
my_radio1.pack(pady=10)
# radio Button 2
my_radio2 = ctk.CTkRadioButton(root, text="No I Don't", value="No", variable=radio_var)
my_radio2.pack(pady=10)

my_button =ctk.CTkButton(root, text="Submit", command=get_radio)
my_button.pack(pady=10)

my_label2 = ctk.CTkLabel(root, text="", font=("Helvetica", 18))
my_label2.pack(pady=10)

root.mainloop()