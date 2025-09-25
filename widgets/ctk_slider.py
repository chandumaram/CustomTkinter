import customtkinter as ctk

# Appearance Mode
ctk.set_appearance_mode("dark") # system (default), light, dark
# Colour Theme
ctk.set_default_color_theme("dark-blue") # blue (default), dark-blue, green

root = ctk.CTk()
root.geometry("600x500+100+100")
root.title("Sliders")


def click_slider(value):
    my_label.configure(text=int(value))

my_slider = ctk.CTkSlider(root, 
                          from_=0, 
                          to=100, 
                          orientation="horizontal", # vertical 
                          number_of_steps=10, 
                          width=400, 
                          height=50, 
                        #   border_width=100, 
                          fg_color="red",
                          progress_color="green", 
                          button_color="yellow", 
                          button_hover_color="orange", 
                          state="normal", # disabled
                          hover=True, # False 
                          command=click_slider)
my_slider.pack(pady=40)

# define starting point
my_slider.set(0)

my_label = ctk.CTkLabel(root, text=my_slider.get(), font=("Helvetica", 18))
my_label.pack(pady=20)


root.mainloop()