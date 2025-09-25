import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Top Level Window")


def open_new_window():
    new_window = ctk.CTkToplevel(root, fg_color="white")
    new_window.title("This is a new window")
    new_window.geometry("400x200")
    new_window.resizable(False, True) # width, height

    def close_new_window():
        new_window.destroy()
        new_window.update()

    # Close the new window
    new_button = ctk.CTkButton(new_window, text="Close Window", command=close_new_window)
    new_button.pack(pady=40)

my_button = ctk.CTkButton(root, text="Open New Window", command=open_new_window)
my_button.pack(pady=40)


root.mainloop()