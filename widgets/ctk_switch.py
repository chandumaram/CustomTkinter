import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Switch")


def click_switch():
    my_label.configure(text=switch_var.get())

def click_button():
    # my_switch.deselect()
    # my_switch.select()
    my_switch.toggle()

# create a StringVar
switch_var = ctk.StringVar(value="on")
# create Switch
my_switch = ctk.CTkSwitch(root, 
                           text="Switch", 
                           variable=switch_var, 
                           onvalue="on", 
                           offvalue="off", 
                           switch_width=100, 
                           switch_height=25, 
                        #    corner_radius=10, 
                           border_color="orange", 
                           border_width=5, 
                           fg_color="red", 
                           progress_color="green", 
                           button_color="pink", 
                           button_hover_color="yellow", 
                           font=("Helvetica", 18), 
                           text_color="blue", 
                           state="normal", # disabled
                           command=click_switch)
my_switch.pack(pady=40)

my_label = ctk.CTkLabel(root, text=switch_var.get(), font=("Helvetica", 18))
my_label.pack(pady=20)

my_button = ctk.CTkButton(root, text="Click Me!", command=click_button)
my_button.pack(pady=20)

root.mainloop()