import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # light, dark, system

# Colour Theme
# ctk.set_default_color_theme("blue") # blue, dark-blue, green
# Custom Colour Theme
ctk.set_default_color_theme("themes/custom-dark-blue.json")

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("My First App")

root.mainloop()