import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Font")


def change_font():
    my_font.configure(underline=False, 
                      overstrike=False, 
                      size=22, 
                      slant="roman"
                      )


my_font = ctk.CTkFont(family="Helvetica", 
                      size=44, 
                      weight="bold",  # bold, normal 
                      slant="italic", # italic, roman 
                      underline=True, 
                      overstrike=True, 
                      )

my_label = ctk.CTkLabel(root, 
                        text="This is Text", 
                        # font=("Helvetica", 18)
                        font=my_font
                        )
my_label.pack(pady=40)

my_button = ctk.CTkButton(root, text="Change Text", command=change_font)
my_button.pack(pady=20)


root.mainloop()