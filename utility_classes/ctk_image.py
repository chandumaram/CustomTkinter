import customtkinter as ctk
from PIL import Image

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Image")


my_image = ctk.CTkImage(light_image=Image.open('images/peacock.jpeg'), 
                        dark_image=Image.open('images/nature.jpeg'), 
                        size=(180, 250), # width, height
                        )

my_label = ctk.CTkLabel(root, text="", image=my_image)
my_label.pack(pady=20)

root.mainloop()