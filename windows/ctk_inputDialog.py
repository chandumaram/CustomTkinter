import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Input Dialog Window")



def click_button():
    dialog = ctk.CTkInputDialog(text="What is your Name?", 
                                title="Hello There!", 
                                fg_color="white", 
                                button_fg_color="red", 
                                button_hover_color="pink", 
                                button_text_color="black", 
                                entry_fg_color="green", 
                                entry_border_color="red", 
                                entry_text_color="white"
                                )
    thing = dialog.get_input()
    if thing:
        my_label.configure(text=f"Hello {thing}")
    else:
        my_label.configure(text="You Forgot To Type Anything!")

# Create a Button
my_button = ctk.CTkButton(root, text="Click Me!", command=click_button)
my_button.pack(pady=40)

# Create a Label
my_label = ctk.CTkLabel(root, text="", font=("Helvetica", 18))
my_label.pack(pady=10)


root.mainloop()