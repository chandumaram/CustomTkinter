import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Option Menu")


def color_picker(choice):
    my_label.configure(text=choice, text_color=choice)

def color_picker2():
    my_label.configure(text=my_option.get(), text_color=my_option.get())

def color_yellow():
    my_option.set("yellow")
    my_label.configure(text=my_option.get(), text_color=my_option.get())

# set the options for our OptionMenu
colors = ["Red", "Blue", "Green"]

# Create OptionMenu
my_option = ctk.CTkOptionMenu(root, 
                              values=colors, 
                              height=50, 
                              width=200, 
                              font=("Helvetica", 18), 
                              fg_color="white", 
                              dropdown_font=("Helvetica", 18), 
                              corner_radius=50, 
                              button_color="red", 
                              button_hover_color="green", 
                              dropdown_hover_color="green", 
                              dropdown_fg_color="blue", 
                              dropdown_text_color="orange", 
                              text_color="red", 
                              hover=True, 
                              anchor="center", # n-s-e-w-center
                              state="normal", 
                              text_color_disabled="black", 
                              dynamic_resizing=False
                            #   command=    color_picker
                              )
my_option.pack(pady=40)

my_label = ctk.CTkLabel(root, text="")
my_label.pack(pady=20)

pick_button = ctk.CTkButton(root, text="Make Choice", command=color_picker2)
pick_button.pack(pady=30)

yellow_btn = ctk.CTkButton(root, text="Pick Yellow", command=color_yellow)
yellow_btn.pack(pady=20)


root.mainloop()